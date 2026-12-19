<script setup lang="ts">
import { computed, ref } from 'vue'
import { withBase } from 'vitepress'
import hubMeta from '../../hub-meta.generated.json'

interface OpenNote {
  label: string
  assignee: string
  pageTitle: string
  file: string
  link: string
  excerpt: string
}

interface RecentChange {
  sha: string
  date: string
  author: string
  message: string
  action: string
  path: string
  title: string
  link: string
  commitUrl: string
}

const openNotes = (hubMeta?.openNotes || []) as OpenNote[]
const recentChanges = (hubMeta?.recentChanges || []) as RecentChange[]
const repoUrl = hubMeta?.repoUrl || 'https://github.com/Mpvov/milestonecap_project_knowledg_hub'

const showAllChanges = ref(false)
const visibleChanges = computed(() =>
  showAllChanges.value ? recentChanges : recentChanges.slice(0, 8)
)

function actionClass(action: string): string {
  if (action === 'THÊM') return 'omnichannel-badge--add'
  if (action === 'XÓA') return 'omnichannel-badge--del'
  return 'omnichannel-badge--edit'
}

function noteIssueUrl(note: OpenNote): string {
  const title = encodeURIComponent(`[Chốt điểm] ${note.pageTitle} (${note.assignee})`)
  const body = encodeURIComponent(
    `### Điểm chờ chốt\n- **File:** \`${note.file}\`\n- **Người phụ trách:** ${note.assignee}\n- **Nội dung:** ${note.excerpt}\n`
  )
  return `${repoUrl}/issues/new?title=${title}&body=${body}`
}
</script>

<template>
  <div class="omnichannel-dashboard">
    <section class="omnichannel-card">
      <div class="omnichannel-card-header">
        <h3 class="omnichannel-card-title">
          ⚠️ Điểm bất ổn / Chờ chốt ({{ openNotes.length }})
        </h3>
        <a class="omnichannel-btn-sm" :href="withBase('/WORKFLOW_GUIDE')">
          Cách note & phân quyền sửa →
        </a>
      </div>

      <p v-if="openNotes.length === 0" style="margin: 0; font-size: 0.9rem;">
        Hiện không có hộp <code>::: warning CẦN CHỐT</code> nào đang mở. Để note khi đọc, bôi đen đoạn văn bất kỳ và bấm <strong>📝 Note đoạn này</strong>.
      </p>

      <ul v-else class="omnichannel-note-list">
        <li v-for="(note, idx) in openNotes" :key="idx" class="omnichannel-note-item">
          <div style="display: flex; flex-wrap: wrap; justify-content: space-between; gap: 0.4rem; margin-bottom: 0.35rem;">
            <span>
              <span class="omnichannel-badge">{{ note.label }}</span>
              <strong style="margin-left: 0.4rem;">@{{ note.assignee }}</strong>
              <span style="margin-left: 0.4rem;">·</span>
              <a :href="withBase(note.link)" style="margin-left: 0.35rem; font-weight: 600;">
                {{ note.pageTitle }}
              </a>
            </span>
            <a class="omnichannel-btn-sm" :href="noteIssueUrl(note)" target="_blank" rel="noopener">
              Mở Issue thảo luận
            </a>
          </div>
          <div style="font-size: 0.88rem;">{{ note.excerpt }}</div>
        </li>
      </ul>
    </section>

    <section class="omnichannel-card">
      <div class="omnichannel-card-header">
        <h3 class="omnichannel-card-title">
          🔄 Hoạt động CRUD gần đây (tự động từ Git)
        </h3>
        <button
          v-if="recentChanges.length > 8"
          type="button"
          class="omnichannel-btn-sm"
          @click="showAllChanges = !showAllChanges"
        >
          {{ showAllChanges ? 'Thu gọn' : `Xem tất cả (${recentChanges.length})` }}
        </button>
      </div>

      <p v-if="recentChanges.length === 0" style="margin: 0; font-size: 0.9rem;">
        Chưa ghi nhận thay đổi gần đây trong <code>docs/</code> hoặc <code>contracts/</code>.
      </p>

      <ul v-else class="omnichannel-change-list">
        <li v-for="(item, idx) in visibleChanges" :key="idx" class="omnichannel-change-item">
          <span class="omnichannel-badge" :class="actionClass(item.action)">{{ item.action }}</span>
          <span style="color: var(--vp-c-text-2); font-size: 0.8rem;">{{ item.date }}</span>
          <a v-if="item.link" :href="withBase(item.link)" style="font-weight: 600;">
            {{ item.title }}
          </a>
          <code v-else>{{ item.path }}</code>
          <span style="color: var(--vp-c-text-2);">— {{ item.author }}: {{ item.message }}</span>
          <a :href="item.commitUrl" target="_blank" rel="noopener" style="font-size: 0.8rem;">
            [{{ item.sha }}]
          </a>
        </li>
      </ul>
    </section>
  </div>
</template>
