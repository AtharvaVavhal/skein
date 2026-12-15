/** @type {import('tailwindcss').Config} */
module.exports = {
  theme: {
    extend: {
      colors: {
        skein: {
          navy: '#0F172A',
          teal: '#14B8A6',
          slate: '#1E293B',
          grey: '#64748B',
          ice: '#F8FAFC',
          white: '#FFFFFF',
        },
      },
      fontFamily: {
        display: ['"Space Grotesk"', 'sans-serif'],
        sans: ['Inter', 'sans-serif'],
        mono: ['"JetBrains Mono"', 'monospace'],
      },
      letterSpacing: {
        wordmark: '0.04em',
        eyebrow: '0.14em',
      },
    },
  },
};
