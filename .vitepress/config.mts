import fs from 'node:fs'
import path from 'node:path'
import { fileURLToPath } from 'node:url'
import { defineConfig } from 'vitepress'
import { withMermaid } from 'vitepress-plugin-mermaid'

const __dirname = path.dirname(fileURLToPath(import.meta.url))
const sidebarPath = path.join(__dirname, 'sidebar.generated.json')
const generatedSidebar = fs.existsSync(sidebarPath)
  ? JSON.parse(fs.readFileSync(sidebarPath, 'utf-8'))
  : []

const config = withMermaid(
  defineConfig({
    srcDir: './docs',
    outDir: './dist/site',
    cacheDir: './.cache/vitepress',
    srcExclude: ['**/sources/**', '**/raw_csv/**', '**/json/**', '**/templates/**'],
    base: process.env.VITEPRESS_BASE || '/',
    title: 'Omnichannel Knowledge Hub',
    description: 'Single Source of Truth — Đồ án Omnichannel (HCMUT K261)',
    lang: 'vi-VN',
    lastUpdated: true,
    markdown: {
      math: true,
    },
    mermaid: {
      theme: 'neutral',
    },
    ignoreDeadLinks: [/\.csv$/, /\.json$/, /\.pdf$/, /^http:\/\/localhost/, /\/admin\//, /llms\.txt$/],
    vite: {
      optimizeDeps: {
        include: ['fastdom', 'fastdom/extensions/fastdom-promised.js'],
      },
    },
    themeConfig: {
      search: {
        provider: 'local',
      },
      outline: {
        level: [2, 3],
        label: 'Mục lục',
      },
      lastUpdated: {
        text: 'Cập nhật lần cuối',
      },
      editLink: {
        pattern: 'https://github.com/Mpvov/milestonecap_project_knowledg_hub/edit/main/docs/:path',
        text: 'Xem / Sửa file gốc trên GitHub',
      },
      nav: [
        { text: 'Trang chủ', link: '/' },
        {
          text: 'Dự án & Đặc tả',
          items: [
            { text: 'Kiến thức & RACI', link: '/KNOWLEDGE' },
            { text: 'Kiến trúc hệ thống', link: '/ARCHITECTURE' },
            { text: 'Danh sách Use Case', link: '/USE_CASES' },
            { text: 'Yêu cầu chức năng (FR)', link: '/REQUIREMENTS' },
          ],
        },
        {
          text: 'Nghiên cứu & ADR',
          items: [
            { text: 'Tổng quan Nghiên cứu', link: '/research/OVERVIEW' },
            { text: 'Thanh toán POS & Web', link: '/research/OMNICHANNEL_PAYMENT_REPORT' },
            { text: 'Thanh toán & Đối soát Sổ kép', link: '/research/OMNICHANNEL_PAYMENT_AND_RECONCILIATION_RESEARCH' },
            { text: 'ADR 0001 · Docs-as-Code & VitePress', link: '/decisions/0001-docs-as-code-and-vitepress-pipeline' },
          ],
        },
        {
          text: 'Tiến độ & Sprint',
          items: [
            { text: 'Nhật ký Catch-up', link: '/PROGRESS' },
            { text: 'Dashboard Google Sheets', link: '/context/CONTEXT_INDEX' },
            { text: 'Kế hoạch Sprint', link: '/context/Sprint_Planning' },
            { text: 'Product Backlog', link: '/context/Product_Backlog' },
          ],
        },
        {
          text: '⚙️ Quản trị & Agent',
          items: [
            { text: 'Hướng dẫn CRUD & Note', link: '/WORKFLOW_GUIDE' },
            { text: 'Bản đồ & Luật tài liệu (Agent Map)', link: '/README' },
            { text: 'Chỉ mục AI (llms.txt)', link: '/llms.txt', target: '_self' },
          ],
        },
        { text: '✏️ Sửa trên Web', link: '/admin/index.html', target: '_self' },
      ],
      sidebar: generatedSidebar,
    },
  })
)

if (config.vite?.optimizeDeps?.include) {
  config.vite.optimizeDeps.include = config.vite.optimizeDeps.include.filter(
    (dep) => dep !== 'debug'
  )
}

export default config
