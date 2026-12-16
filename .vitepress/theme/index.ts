import DefaultTheme from 'vitepress/theme'
import { h } from 'vue'
import DocMetaBar from './components/DocMetaBar.vue'
import HubDashboard from './components/HubDashboard.vue'
import SelectionNoteButton from './components/SelectionNoteButton.vue'
import './custom.css'

export default {
  extends: DefaultTheme,
  Layout: () => {
    return h(DefaultTheme.Layout, null, {
      'doc-before': () => h(DocMetaBar),
      'layout-bottom': () => h(SelectionNoteButton),
    })
  },
  enhanceApp({ app }) {
    app.component('HubDashboard', HubDashboard)
  },
}
