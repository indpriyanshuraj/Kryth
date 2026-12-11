import { defineConfig } from 'vitepress'

export default defineConfig({
  title: 'Kryth',
  description:
    'A general-purpose, statically typed language with ownership-based memory safety.',
  base: '/Kryth/',
  cleanUrls: true,
  lastUpdated: true,
  markdown: {
    languageAlias: {
      kryth: 'rust',
      ebnf: 'txt'
    }
  },
  head: [
    ['meta', { name: 'theme-color', content: '#0f172a' }],
    ['meta', { name: 'color-scheme', content: 'light dark' }]
  ],
  themeConfig: {
    nav: [
      { text: 'Guide', link: '/guide/what-is-kryth' },
      { text: 'Specification', link: '/spec/' },
      { text: 'Decisions', link: '/decisions/' },
      { text: 'Platforms', link: '/platform/termux' }
    ],
    sidebar: {
      '/guide/': [
        {
          text: 'Guide',
          items: [
            { text: 'What is Kryth?', link: '/guide/what-is-kryth' },
            { text: 'Getting started', link: '/guide/getting-started' },
            { text: 'The toolchain', link: '/guide/toolchain' },
            { text: 'Project layout', link: '/guide/project-layout' }
          ]
        }
      ],
      '/spec/': [
        {
          text: 'Specification',
          items: [
            { text: 'Scope and reading order', link: '/spec/' },
            { text: 'Lexical structure', link: '/spec/lexical' },
            { text: 'Grammar', link: '/spec/grammar' },
            { text: 'Types', link: '/spec/types' },
            { text: 'Memory model', link: '/spec/memory' },
            { text: 'Errors and panics', link: '/spec/errors' },
            { text: 'Modules and packages', link: '/spec/modules' },
            { text: 'Execution modes', link: '/spec/execution' }
          ]
        }
      ],
      '/decisions/': [
        {
          text: 'Decision records',
          items: [
            { text: 'Index and process', link: '/decisions/' },
            { text: '0001 Hybrid blocks', link: '/decisions/0001-hybrid-block-syntax' },
            { text: '0002 Semicolons and tail values', link: '/decisions/0002-semicolons-and-tail-values' },
            { text: '0003 Integer widths', link: '/decisions/0003-integer-widths' },
            { text: '0004 Two-channel errors', link: '/decisions/0004-error-model' },
            { text: '0005 No lifetimes in v1', link: '/decisions/0005-no-lifetimes-v1' },
            { text: '0006 LLVM is optional', link: '/decisions/0006-llvm-optional-backend' },
            { text: '0007 Repository split', link: '/decisions/0007-repo-split' }
          ]
        }
      ],
      '/platform/': [
        {
          text: 'Platforms',
          items: [
            { text: 'Linux, macOS, Windows', link: '/platform/desktop' },
            { text: 'Android', link: '/platform/android' },
            { text: 'Termux', link: '/platform/termux' }
          ]
        }
      ],
      '/contributing/': [
        {
          text: 'Contributing',
          items: [
            { text: 'Workflow', link: '/contributing/workflow' },
            { text: 'Commits and pull requests', link: '/contributing/commits' },
            { text: 'Signing', link: '/contributing/signing' },
            { text: 'Style and review', link: '/contributing/style' }
          ]
        }
      ]
    },
    socialLinks: [
      { icon: 'github', link: 'https://github.com/indpriyanshuraj/Kryth' }
    ],
    editLink: {
      pattern: 'https://github.com/indpriyanshuraj/Kryth/edit/main/docs/:path',
      text: 'Edit this page'
    },
    footer: {
      message: 'Licensed under Apache-2.0. Documentation built with VitePress (MIT).',
      copyright: 'Copyright 2026 The Kryth and Nexil Authors'
    },
    search: { provider: 'local' },
    outline: { level: [2, 3] }
  }
})
