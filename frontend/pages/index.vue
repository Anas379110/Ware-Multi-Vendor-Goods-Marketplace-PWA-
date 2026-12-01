<template>
  <div>
    <section class="hero">
      <div class="hero-blob" style="width: 340px; height: 340px; top: -120px; inset-inline-start: -90px; background: rgba(186, 117, 23, 0.28);" aria-hidden="true" />
      <div class="hero-blob" style="width: 400px; height: 400px; bottom: -160px; inset-inline-end: -80px; background: rgba(9, 50, 88, 0.7);" aria-hidden="true" />
      <div class="hero-inner">
        <div>
          <h1 class="hero-title">{{ $t("home.title") }}</h1>
          <p class="hero-sub">{{ $t("home.subtitle") }}</p>
          <a href="#products" class="hero-cta">{{ $t("home.cta") }}</a>
          <ul class="hero-trust">
            <li v-for="item in $tm('home.trust')" :key="item">{{ $rt(item) }}</li>
          </ul>
        </div>
        <div class="hero-collage" aria-hidden="true">
          <div class="hero-collage-item" style="top: 8px; inset-inline-start: 6px; width: 210px; transform: rotate(-6deg);">
            <ProductArt slug="hero-a" kind="headphones" title="" style="width: 100%; aspect-ratio: 4/5; display: block;" />
          </div>
          <div class="hero-collage-item" style="top: 90px; inset-inline-end: 10px; width: 185px; transform: rotate(5deg);">
            <ProductArt slug="hero-b" kind="lamp" title="" style="width: 100%; aspect-ratio: 4/5; display: block;" />
          </div>
          <div class="hero-collage-item" style="bottom: 0; inset-inline-start: 120px; width: 160px; transform: rotate(-2deg);">
            <ProductArt slug="hero-c" kind="shirt" title="" style="width: 100%; aspect-ratio: 4/5; display: block;" />
          </div>
        </div>
      </div>
    </section>

    <div class="container">
      <section v-if="categories.length">
        <h2 class="section-title">{{ $t("home.categories") }}</h2>
        <div class="chip-row">
          <button class="chip" :class="{ active: activeCategory === null }" @click="selectCategory(null)">
            <LayoutGrid :size="16" />
            {{ $t("home.all") }}
          </button>
          <button
            v-for="cat in categories"
            :key="cat.id"
            class="chip"
            :class="{ active: activeCategory === cat.slug }"
            @click="selectCategory(cat.slug)"
          >
            <CategoryIcon :name="cat.icon" :size="16" />
            {{ cat.name }}
          </button>
        </div>
      </section>

      <section id="products">
        <h2 class="section-title">{{ $t("home.products_title") }}</h2>
        <p v-if="pending" class="text-muted">{{ $t("home.loading") }}</p>
        <p v-else-if="!products.length" class="text-muted">{{ $t("home.empty") }}</p>
        <div v-else class="product-grid">
          <ProductCard v-for="product in products" :key="product.id" :product="product" />
        </div>
      </section>
    </div>
  </div>
</template>

<script setup>
import { LayoutGrid } from "lucide-vue-next";

const route = useRoute();
const router = useRouter();
const { request } = useApi();

const products = ref([]);
const categories = ref([]);
const pending = ref(true);
const activeCategory = ref(route.query.category || null);

async function loadCategories() {
  const cats = await request("/categories");
  categories.value = cats.results || cats;
}

async function loadProducts() {
  pending.value = true;
  try {
    const params = {};
    if (route.query.search) params.search = route.query.search;
    if (activeCategory.value) params.category = activeCategory.value;
    const data = await request("/products", { params });
    products.value = data.results || data;
  } finally {
    pending.value = false;
  }
}

function selectCategory(slug) {
  activeCategory.value = slug;
  router.push({ path: "/", query: { ...route.query, category: slug || undefined } });
}

watch(() => route.query, loadProducts, { deep: true });

onMounted(() => {
  loadCategories();
  loadProducts();
});
</script>
