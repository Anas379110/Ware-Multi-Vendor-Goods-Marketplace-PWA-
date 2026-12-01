<template>
  <svg viewBox="0 0 400 300" role="img" :aria-label="title" preserveAspectRatio="xMidYMid slice" :class="className">
    <defs>
      <linearGradient :id="`bg-${uid}`" x1="0" y1="0" x2="0" y2="1">
        <stop offset="0" :stop-color="p.backdrop[0]" />
        <stop offset="1" :stop-color="p.backdrop[1]" />
      </linearGradient>
      <radialGradient :id="`spot-${uid}`" cx="0.5" cy="0.32" r="0.55">
        <stop offset="0" stop-color="#ffffff" stop-opacity="0.9" />
        <stop offset="1" stop-color="#ffffff" stop-opacity="0" />
      </radialGradient>
      <linearGradient :id="`body-${uid}`" x1="0" y1="0" x2="1" y2="1">
        <stop offset="0" :stop-color="p.light" />
        <stop offset="0.45" :stop-color="p.mid" />
        <stop offset="1" :stop-color="p.deep" />
      </linearGradient>
      <filter :id="`grain-${uid}`" x="0" y="0" width="100%" height="100%">
        <feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="2" result="noise" />
        <feColorMatrix in="noise" type="matrix" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0.35 0.35 0.35 0 0" />
      </filter>
      <filter :id="`soft-${uid}`" x="-40%" y="-40%" width="180%" height="180%">
        <feGaussianBlur stdDeviation="10" />
      </filter>
      <clipPath :id="`clip-${uid}`"><path :d="g.body" /></clipPath>
    </defs>

    <rect width="400" height="300" :fill="`url(#bg-${uid})`" />
    <ellipse cx="200" cy="110" rx="170" ry="120" :fill="`url(#spot-${uid})`" />
    <rect x="0" y="242" width="400" height="58" :fill="p.deep" opacity="0.06" />
    <ellipse cx="200" cy="246" rx="95" ry="12" :fill="p.deep" opacity="0.35" :filter="`url(#soft-${uid})`" />

    <path :d="g.body" :fill="`url(#body-${uid})`" :stroke="p.deep" stroke-width="3" stroke-linejoin="round" />
    <g :clip-path="`url(#clip-${uid})`">
      <rect width="400" height="300" :filter="`url(#grain-${uid})`" opacity="0.5" />
      <ellipse cx="150" cy="90" rx="120" ry="90" fill="#ffffff" opacity="0.28" :filter="`url(#soft-${uid})`" />
    </g>
    <path v-for="(d, i) in g.details" :key="`d${i}`" :d="d" fill="none" :stroke="p.deep" stroke-width="2" stroke-linecap="round" opacity="0.65" />
    <path v-for="(d, i) in g.folds" :key="`f${i}`" :d="d" fill="none" :stroke="p.deep" stroke-width="4" stroke-linecap="round" opacity="0.18" />
  </svg>
</template>

<script setup>
const PALETTES = [
  { deep: "#0b3a63", mid: "#1257a0", light: "#5f97d4", backdrop: ["#eef4fa", "#d9e7f4"] },
  { deep: "#7a5410", mid: "#c98a2d", light: "#eec27e", backdrop: ["#faf3e6", "#f3e5c9"] },
  { deep: "#3a3f4a", mid: "#6b7280", light: "#b6bdc9", backdrop: ["#f2f3f5", "#e2e5ea"] },
  { deep: "#0b4a3e", mid: "#12836e", light: "#5fb8a4", backdrop: ["#eef6f3", "#dcebe5"] },
  { deep: "#5b2a6e", mid: "#8a4ba0", light: "#c39bd4", backdrop: ["#f6f0f9", "#e9ddef"] },
  { deep: "#7a2e1d", mid: "#c05a2d", light: "#e8a17e", backdrop: ["#faf0e6", "#f3ddc9"] },
  { deep: "#174a56", mid: "#2f8296", light: "#83c0ce", backdrop: ["#edf5f7", "#d9e9ed"] },
  { deep: "#4a4410", mid: "#8a832d", light: "#cdc27e", backdrop: ["#f7f6ea", "#eae7cd"] },
];

const KINDS = {
  headphones: {
    body: "M140 200 L140 160 Q140 96 200 96 Q260 96 260 160 L260 200 L244 200 L244 162 Q244 112 200 112 Q156 112 156 162 L156 200 Z M128 196 Q128 176 146 176 L152 176 L152 232 L146 232 Q128 232 128 212 Z M272 196 Q272 176 254 176 L248 176 L248 232 L254 232 Q272 232 272 212 Z",
    details: ["M152 176 L152 232", "M248 176 L248 232", "M156 150 Q200 122 244 150"],
    folds: [],
  },
  charger: {
    body: "M168 120 L232 120 L232 210 Q232 224 218 224 L182 224 Q168 224 168 210 Z M184 120 L184 96 L192 96 L192 120 Z M208 120 L208 96 L216 96 L216 120 Z",
    details: ["M200 140 L188 176 L200 176 L196 204 L214 168 L202 168 L208 140 Z"],
    folds: [],
  },
  dumbbell: {
    body: "M108 176 L108 224 L132 224 L132 168 L108 168 Z M268 168 L292 168 L292 224 L268 224 Z M132 184 L268 184 L268 208 L132 208 Z",
    details: ["M120 168 L120 224", "M280 168 L280 224", "M156 184 L156 208", "M244 184 L244 208"],
    folds: [],
  },
  lamp: {
    body: "M160 84 L240 84 L256 160 L144 160 Z M192 160 L208 160 L208 216 L192 216 Z M168 216 L232 216 L240 236 L160 236 Z",
    details: ["M160 84 L144 160", "M240 84 L256 160", "M172 100 L228 100"],
    folds: ["M180 92 L172 152", "M220 92 L228 152"],
  },
  shoe: {
    body: "M118 206 L118 158 Q150 146 176 162 Q206 180 252 184 Q288 187 294 200 L294 206 Z M118 206 L294 206 L294 216 Q206 226 118 216 Z",
    details: ["M118 206 L294 206", "M138 160 L154 176 M158 154 L174 170 M178 156 L194 172", "M252 184 Q262 195 258 206"],
    folds: [],
  },
  shirt: {
    body: "M168 68 L136 84 L108 132 L140 148 L154 124 L154 218 L246 218 L246 124 L260 148 L292 132 L264 84 L232 68 Q216 92 200 92 Q184 92 168 68 Z",
    details: ["M168 68 Q184 92 200 92 Q216 92 232 68", "M200 96 L200 216", "M154 210 L246 210"],
    folds: ["M170 120 L168 200", "M230 120 L232 200"],
  },
  box: {
    body: "M128 120 L200 84 L272 120 L272 216 L200 252 L128 216 Z M128 120 L200 156 L272 120 M200 156 L200 252",
    details: ["M164 102 L236 138", "M200 84 L200 156"],
    folds: [],
  },
};

function hash(text) {
  let h = 0;
  for (let i = 0; i < text.length; i += 1) h = (h * 31 + text.charCodeAt(i)) >>> 0;
  return h;
}

const props = defineProps({
  slug: { type: String, required: true },
  kind: { type: String, default: "box" },
  title: { type: String, default: "" },
  className: { type: String, default: "" },
});

const p = PALETTES[hash(props.slug) % PALETTES.length];
const g = KINDS[props.kind] || KINDS.box;
const uid = hash(props.slug).toString(36);
</script>
