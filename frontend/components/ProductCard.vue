<template>
  <NuxtLink :to="`/products/${product.slug}`" class="product-card">
    <div class="product-card-art">
      <img
        v-if="product.primary_image_url"
        :src="product.primary_image_url"
        :alt="product.name"
        style="width: 100%; height: 100%; object-fit: cover;"
      />
      <ProductArt v-else :slug="product.slug" :kind="artKind(product)" :title="product.name" class="product-card-art-svg" />
      <button
        v-if="auth.isAuthenticated"
        class="wishlist-btn"
        :aria-label="$t('product.add_to_wishlist')"
        @click.prevent="toggleWishlist"
      >
        <Heart :size="15" :fill="isWishlisted ? 'var(--color-danger)' : 'none'" :color="isWishlisted ? 'var(--color-danger)' : '#888'" />
      </button>
    </div>
    <div class="product-card-body">
      <h3 class="product-card-title">{{ product.name }}</h3>
      <RatingStars :rating="product.average_rating" :count="product.review_count" :size="12" />
      <div class="product-card-price-row">
        <span class="product-card-price">{{ formatPrice(product.price) }}</span>
        <span class="product-card-currency">{{ $t("products.currency") }}</span>
        <span v-if="!product.in_stock" class="badge-danger">{{ $t("product.out_of_stock") }}</span>
      </div>
    </div>
  </NuxtLink>
</template>

<script setup>
import { Heart } from "lucide-vue-next";
import { useAuthStore } from "~/stores/auth";
import { useWishlistStore } from "~/stores/wishlist";

const props = defineProps({
  product: { type: Object, required: true },
});

const auth = useAuthStore();
const wishlist = useWishlistStore();
const { formatPrice, artKind } = useFormat();

const isWishlisted = computed(() => wishlist.isWishlisted(props.product.id));

function toggleWishlist() {
  wishlist.toggle(props.product.id);
}
</script>
