<template>
	<ProductsView />
</template>

<script lang="ts">
import { defineComponent } from "vue"
import ProductsView from "./views/ProductsView.vue"

export default defineComponent({
	name: "App",
	components: {
		ProductsView
	}
})
</script>