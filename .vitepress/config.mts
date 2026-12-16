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
    rewrites: {
      'README.md': 'index.md',
    },
    base: process.env.VITEPRESS_BASE || '/',
    title: 'Omnify Knowledge Hub',
    description: 'Single Source of Truth — Đồ án Omnichannel (HCMUT K261)',
    lang: 'vi-VN',
    lastUpdated: true,
    markdown: {
      math: true,
    },
    mermaid: {
      theme: 'neutral',
    },
    ignoreDeadLinks: [/\.csv$/, /\.json$/, /\.pdf$/, /^http:\/\/localhost/, /\/admin\//],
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
        { text: 'Tổng quan', link: '/' },
        { text: 'Kiến trúc', link: '/ARCHITECTURE' },
        { text: 'Nghiên cứu', link: '/research/OVERVIEW' },
        { text: 'ADR', link: '/decisions/0001-docs-as-code-and-vitepress-pipeline' },
        { text: 'Sprint & Backlog', link: '/context/CONTEXT_INDEX' },
        { text: 'Hướng dẫn CRUD', link: '/WORKFLOW_GUIDE' },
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
