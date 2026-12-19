<script setup lang="ts">
import { computed } from 'vue'
import { useData, withBase } from 'vitepress'

const { frontmatter, page } = useData()

const hasMeta = computed(() => {
  return Boolean(frontmatter.value.owner || frontmatter.value.status || frontmatter.value.updated)
})

const statusClass = computed(() => {
  const s = String(frontmatter.value.status || '').toLowerCase()
  if (s === 'final') return 'omnichannel-pill--final'
  if (s === 'draft' || s === 'review') return 'omnichannel-pill--draft'
  return ''
})

const issueUrl = computed(() => {
  const title = frontmatter.value.title || page.value.title || page.value.relativePath
  const owner = frontmatter.value.owner || 'Nhóm Omnichannel'
  const filePath = page.value.relativePath
  const issueTitle = encodeURIComponent(`[Note] ${title}: cần kiểm tra lại`)
  const issueBody = encodeURIComponent(
    `### Điểm cần xem lại\n- **Tài liệu:** \`docs/${filePath}\`\n- **Phụ trách (Owner):** ${owner}\n\n### Mô tả bất ổn / đề xuất sửa\n(Mô tả ngắn tại đây)\n`
  )
  return `https://github.com/Mpvov/milestonecap_project_knowledg_hub/issues/new?title=${issueTitle}&body=${issueBody}`
})
</script>

<template>
  <div v-if="hasMeta" class="omnichannel-meta-bar">
    <div class="omnichannel-meta-pills">
      <span v-if="frontmatter.owner" class="omnichannel-pill">
        👤 Phụ trách: {{ frontmatter.owner }}
      </span>
      <span v-if="frontmatter.status" class="omnichannel-pill" :class="statusClass">
        ● {{ frontmatter.status }}
      </span>
      <span v-if="frontmatter.updated" class="omnichannel-pill">
        📅 {{ String(frontmatter.updated).slice(0, 10) }}
      </span>
    </div>
    <div class="omnichannel-meta-actions">
      <a class="omnichannel-btn-sm" :href="withBase('/admin/index.html')" target="_self">
        ✏️ Sửa nhanh trên Web CMS
      </a>
      <a class="omnichannel-btn-sm" :href="issueUrl" target="_blank" rel="noopener">
        🚩 Note trang này
      </a>
    </div>
  </div>
</template>
