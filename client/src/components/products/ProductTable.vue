<template>
    <div class="overflow-hidden rounded-2xl border border-gray-200 bg-white shadow-sm">
        <div class="border-b border-gray-200 px-5 py-4">
            <div class="flex items-center justify-between">
                <div>
                    <h2 class="text-lg font-semibold text-gray-900">
                        Products
                    </h2>

                    <p class="mt-1 text-sm text-gray-500">
                        Search, filter and manage product records
                    </p>
                </div>

                <div class="rounded-full bg-gray-100 px-3 py-1 text-sm font-medium text-gray-700">
                    {{ total }} records
                </div>
            </div>
        </div>

        <div class="overflow-x-auto">
            <table class="min-w-full divide-y divide-gray-200">
                <thead class="bg-gray-50">
                    <tr>
                        <th class="px-5 py-3 text-left text-xs font-semibold uppercase tracking-wider text-gray-500">
                            Product
                        </th>

                        <th class="px-5 py-3 text-left text-xs font-semibold uppercase tracking-wider text-gray-500">
                            SKU
                        </th>

                        <th class="px-5 py-3 text-left text-xs font-semibold uppercase tracking-wider text-gray-500">
                            Family
                        </th>

                        <th class="px-5 py-3 text-left text-xs font-semibold uppercase tracking-wider text-gray-500">
                            Brand
                        </th>

                        <th class="px-5 py-3 text-left text-xs font-semibold uppercase tracking-wider text-gray-500">
                            Vendor
                        </th>

                        <th class="px-5 py-3 text-left text-xs font-semibold uppercase tracking-wider text-gray-500">
                            Inventory
                        </th>

                        <th class="px-5 py-3 text-left text-xs font-semibold uppercase tracking-wider text-gray-500">
                            Price
                        </th>

                        <th class="px-5 py-3 text-left text-xs font-semibold uppercase tracking-wider text-gray-500">
                            Status
                        </th>
                    </tr>
                </thead>

                <tbody class="divide-y divide-gray-100 bg-white">
                    <tr v-if="loading">
                        <td
                            colspan="9"
                            class="px-5 py-10 text-center text-sm text-gray-500"
                        >
                            Loading products...
                        </td>
                    </tr>

                    <tr v-else-if="products.length === 0">
                        <td
                            colspan="9"
                            class="px-5 py-10 text-center text-sm text-gray-500"
                        >
                            No products found
                        </td>
                    </tr>

                    <tr
                        v-for="product in products"
                        v-else
                        :key="product.id"
                        class="transition hover:bg-gray-50"
                    >
                        <td class="px-5 py-4">
                            <div class="flex items-center gap-3">
                                <div class="h-11 w-11 overflow-hidden rounded-xl bg-gray-100">
                                    <img
                                        v-if="product.image_url"
                                        :src="product.image_url"
                                        :alt="product.name"
                                        class="h-full w-full object-cover"
                                    />

                                    <div
                                        v-else
                                        class="flex h-full w-full items-center justify-center text-sm font-semibold text-gray-500"
                                    >
                                        {{ product.name.charAt(0).toUpperCase() }}
                                    </div>
                                </div>

                                <div>
                                    <p class="font-medium text-gray-900">
                                        {{ product.name }}
                                    </p>

                                    <p class="max-w-xs truncate text-sm text-gray-500">
                                        {{ product.description || "No description" }}
                                    </p>
                                </div>
                            </div>
                        </td>

                        <td class="px-5 py-4 text-sm font-medium text-gray-700">
                            {{ product.sku }}
                        </td>

                        <td class="px-5 py-4 text-sm text-gray-600">
                            {{ product.product_family?.name || "—" }}
                        </td>

                        <td class="px-5 py-4 text-sm text-gray-600">
                            {{ product.brand?.name || "—" }}
                        </td>

                        <td class="px-5 py-4 text-sm text-gray-600">
                            {{ product.vendor?.name || "—" }}
                        </td>

                        <td class="px-5 py-4 text-sm text-gray-700">
                            {{ product.inventory_quantity }}
                        </td>

                        <td class="px-5 py-4 text-sm text-gray-700">
                            {{ formatPrice(product.price) }}
                        </td>

                        <td class="px-5 py-4">
                            <span :class="getStatusClass(product.status)">
                                {{ product.status }}
                            </span>
                        </td>
                    </tr>
                </tbody>
            </table>
        </div>

        <div class="flex items-center justify-between border-t border-gray-200 px-5 py-4">
            <p class="text-sm text-gray-500">
                Page {{ page }} of {{ totalPages }}
            </p>

            <div class="flex gap-2">
                <button
                    type="button"
                    :disabled="page <= 1"
                    class="rounded-lg border border-gray-300 px-3 py-2 text-sm font-medium text-gray-700 disabled:cursor-not-allowed disabled:opacity-40"
                    @click="$emit('change-page', page - 1)"
                >
                    Previous
                </button>

                <button
                    type="button"
                    :disabled="page >= totalPages"
                    class="rounded-lg border border-gray-300 px-3 py-2 text-sm font-medium text-gray-700 disabled:cursor-not-allowed disabled:opacity-40"
                    @click="$emit('change-page', page + 1)"
                >
                    Next
                </button>
            </div>
        </div>
    </div>
</template>

<script lang="ts">
import { defineComponent } from "vue"
import type { Product, ProductStatus } from "../../types/product"

export default defineComponent({
    name: "ProductTable",

    props: {
        products: {
            type: Array as () => Product[],
            required: true
        },
        loading: {
            type: Boolean,
            required: true
        },
        total: {
            type: Number,
            required: true
        },
        page: {
            type: Number,
            required: true
        },
        limit: {
            type: Number,
            required: true
        }
    },

    emits: ["change-page"],

    computed: {
        totalPages(): number {
            return Math.max(1, Math.ceil(this.total / this.limit))
        }
    },

    methods: {
        formatPrice(price: number | null): string {
            if (price === null) {
                return "—"
            }

            return `$${(price / 100).toFixed(2)}`
        },

        getStatusClass(status: ProductStatus): string {
            const baseClass = "inline-flex rounded-full px-2.5 py-1 text-xs font-semibold capitalize"

            if (status === "active") {
                return `${baseClass} bg-green-100 text-green-700`
            }

            if (status === "inactive") {
                return `${baseClass} bg-gray-100 text-gray-700`
            }

            return `${baseClass} bg-yellow-100 text-yellow-700`
        }
    }
})
</script>