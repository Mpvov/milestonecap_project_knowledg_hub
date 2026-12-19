<script setup lang="ts">
import { computed, onBeforeUnmount, onMounted, ref } from 'vue'
import { useData, withBase } from 'vitepress'

const { frontmatter, page } = useData()

const showButton = ref(false)
const showModal = ref(false)
const btnTop = ref(0)
const btnLeft = ref(0)
const selectedText = ref('')
const nearestAnchor = ref('')
const userNote = ref('')
const copied = ref(false)

const ownerName = computed(() => String(frontmatter.value.owner || 'Nhóm Omnichannel'))

const ownerTag = computed(() => {
  const n = ownerName.value.toLowerCase()
  if (n.includes('phú')) return '@Mpvov (Nguyễn Miên Phú)'
  return `@${ownerName.value}`
})

function findNearestHeadingAnchor(node: Node | null): string {
  let el: HTMLElement | null =
    node instanceof HTMLElement ? node : node?.parentElement || null
  while (el && !el.classList.contains('vp-doc')) {
    if (/^H[1-4]$/.test(el.tagName) && el.id) {
      return `#${el.id}`
    }
    let prev = el.previousElementSibling as HTMLElement | null
    while (prev) {
      if (/^H[1-4]$/.test(prev.tagName) && prev.id) {
        return `#${prev.id}`
      }
      prev = prev.previousElementSibling as HTMLElement | null
    }
    el = el.parentElement
  }
  return ''
}

function handleSelection() {
  if (showModal.value) return
  const sel = window.getSelection()
  if (!sel || sel.isCollapsed || sel.rangeCount === 0) {
    showButton.value = false
    return
  }
  const text = sel.toString().trim()
  if (text.length < 8) {
    showButton.value = false
    return
  }
  const range = sel.getRangeAt(0)
  const container = range.commonAncestorContainer
  const hostEl = container instanceof HTMLElement ? container : container.parentElement
  if (!hostEl || !hostEl.closest('.vp-doc')) {
    showButton.value = false
    return
  }
  const rect = range.getBoundingClientRect()
  if (rect.width === 0 && rect.height === 0) {
    showButton.value = false
    return
  }
  selectedText.value = text.slice(0, 600)
  nearestAnchor.value = findNearestHeadingAnchor(container)
  btnTop.value = Math.max(12, rect.top - 40)
  btnLeft.value = Math.min(window.innerWidth - 170, Math.max(12, rect.left))
  showButton.value = true
}

function openModal() {
  copied.value = false
  userNote.value = ''
  showButton.value = false
  showModal.value = true
}

function closeModal() {
  showModal.value = false
}

function openGitHubIssue() {
  const relPath = page.value.relativePath
  const titleText = frontmatter.value.title || page.value.title || relPath
  const pageUrl = `${window.location.origin}${window.location.pathname}${nearestAnchor.value}`
  const issueTitle = encodeURIComponent(`[Note] ${titleText}: cần xem lại`)
  const issueBody = encodeURIComponent(
    `### Đoạn được đánh dấu\n> ${selectedText.value.replace(/\n/g, '\n> ')}\n\n### Thông tin vị trí\n- **File:** \`docs/${relPath}\` ${nearestAnchor.value}\n- **Link trang:** ${pageUrl}\n- **Phụ trách (Owner):** ${ownerTag.value}\n\n### Ghi chú / Đề xuất sửa\n${userNote.value.trim() || '(Cần xem lại và chốt phương án sửa)'}\n`
  )
  const url = `https://github.com/Mpvov/milestonecap_project_knowledg_hub/issues/new?title=${issueTitle}&body=${issueBody}`
  window.open(url, '_blank', 'noopener')
}

async function copyCalloutBlock() {
  const today = new Date().toISOString().slice(0, 10)
  const noteLine = userNote.value.trim() || 'Cần kiểm tra lại và cập nhật đoạn này.'
  const quoteLines = selectedText.value
    .split('\n')
    .map((l) => `> ${l}`)
    .join('\n')
  const block = `::: warning CẦN CHỐT (@${ownerName.value} — ${today})\n${quoteLines}\n\n${noteLine}\n:::\n`
  try {
    await navigator.clipboard.writeText(block)
    copied.value = true
  } catch {
    copied.value = false
  }
}

onMounted(() => {
  document.addEventListener('mouseup', handleSelection)
  document.addEventListener('keyup', handleSelection)
})

onBeforeUnmount(() => {
  document.removeEventListener('mouseup', handleSelection)
  document.removeEventListener('keyup', handleSelection)
})
</script>

<template>
  <div>
    <button
      v-if="showButton"
      type="button"
      class="omnichannel-float-note-btn"
      :style="{ top: `${btnTop}px`, left: `${btnLeft}px` }"
      @mousedown.prevent
      @click="openModal"
    >
      📝 Note đoạn này
    </button>

    <div v-if="showModal" class="omnichannel-modal-backdrop" @click.self="closeModal">
      <div class="omnichannel-modal" role="dialog" aria-modal="true" aria-label="Note đoạn tài liệu">
        <div style="display: flex; justify-content: space-between; align-items: center;">
          <strong>📝 Note đoạn bất ổn · Gửi cho {{ ownerName }}</strong>
          <button type="button" class="omnichannel-btn-sm" @click="closeModal">✕ Đóng</button>
        </div>

        <blockquote class="omnichannel-quote">
          {{ selectedText }}
        </blockquote>

        <div style="font-size: 0.8rem; color: var(--vp-c-text-2); margin-bottom: 0.4rem;">
          Vị trí: <code>docs/{{ page.relativePath }}</code>{{ nearestAnchor }}
        </div>

        <textarea
          v-model="userNote"
          class="omnichannel-textarea"
          placeholder="Nhập ghi chú, câu hỏi hoặc nội dung đề xuất sửa..."
        />

        <div class="omnichannel-modal-actions">
          <a class="omnichannel-btn-sm" :href="withBase('/admin/index.html')" target="_self">
            ✏️ Mở Web CMS
          </a>
          <button type="button" class="omnichannel-btn-sm" @click="copyCalloutBlock">
            {{ copied ? '✅ Đã copy khối CẦN CHỐT!' : '📋 Copy khối CẦN CHỐT' }}
          </button>
          <button type="button" class="omnichannel-btn-primary" @click="openGitHubIssue">
            🚀 Mở GitHub Issue
          </button>
        </div>
      </div>
    </div>
  </div>
</template>
