<template>
    <div class="rounded-2xl border border-gray-200 bg-white p-4 shadow-sm">
        <div class="grid grid-cols-1 gap-4 md:grid-cols-5">
            <div class="md:col-span-2">
                <label class="mb-1 block text-sm font-medium text-gray-700">
                    Search
                </label>

                <input
                    :value="search"
                    type="text"
                    placeholder="Search by name, SKU or description"
                    class="w-full rounded-xl border border-gray-300 px-4 py-2.5 text-sm outline-none transition focus:border-gray-900 focus:ring-2 focus:ring-gray-200"
                    @input="handleSearchInput"
                />
            </div>

            <div>
                <label class="mb-1 block text-sm font-medium text-gray-700">
                    Brand
                </label>

                <select
                    :value="brandId || ''"
                    class="w-full rounded-xl border border-gray-300 px-4 py-2.5 text-sm outline-none transition focus:border-gray-900 focus:ring-2 focus:ring-gray-200"
                    @change="handleBrandChange"
                >
                    <option value="">All brands</option>
                    <option
                        v-for="brand in brands"
                        :key="brand.id"
                        :value="brand.id"
                    >
                        {{ brand.name }}
                    </option>
                </select>
            </div>

            <div>
                <label class="mb-1 block text-sm font-medium text-gray-700">
                    Vendor
                </label>

                <select
                    :value="vendorId || ''"
                    class="w-full rounded-xl border border-gray-300 px-4 py-2.5 text-sm outline-none transition focus:border-gray-900 focus:ring-2 focus:ring-gray-200"
                    @change="handleVendorChange"
                >
                    <option value="">All vendors</option>
                    <option
                        v-for="vendor in vendors"
                        :key="vendor.id"
                        :value="vendor.id"
                    >
                        {{ vendor.name }}
                    </option>
                </select>
            </div>

            <div>
                <label class="mb-1 block text-sm font-medium text-gray-700">
                    Status
                </label>

                <select
                    :value="status || ''"
                    class="w-full rounded-xl border border-gray-300 px-4 py-2.5 text-sm outline-none transition focus:border-gray-900 focus:ring-2 focus:ring-gray-200"
                    @change="handleStatusChange"
                >
                    <option value="">All statuses</option>
                    <option value="active">Active</option>
                    <option value="inactive">Inactive</option>
                    <option value="draft">Draft</option>
                </select>
            </div>

            <div>
                <label class="mb-1 block text-sm font-medium text-gray-700">
                    Family
                </label>

                <select
                    :value="productFamilyId || ''"
                    class="w-full rounded-xl border border-gray-300 px-4 py-2.5 text-sm outline-none transition focus:border-gray-900 focus:ring-2 focus:ring-gray-200"
                    @change="handleProductFamilyChange"
                >
                    <option value="">All families</option>
                    <option
                        v-for="family in productFamilies"
                        :key="family.id"
                        :value="family.id"
                    >
                        {{ family.name }}
                    </option>
                </select>
            </div>

            <div>
                <label class="mb-1 block text-sm font-medium text-gray-700">
                    Sort by
                </label>

                <select
                    :value="sortBy"
                    class="w-full rounded-xl border border-gray-300 px-4 py-2.5 text-sm outline-none transition focus:border-gray-900 focus:ring-2 focus:ring-gray-200"
                    @change="handleSortByChange"
                >
                    <option value="name">Name</option>
                    <option value="sku">SKU</option>
                    <option value="inventory_quantity">Inventory</option>
                    <option value="price">Price</option>
                    <option value="status">Status</option>
                </select>
            </div>

            <div>
                <label class="mb-1 block text-sm font-medium text-gray-700">
                    Order
                </label>

                <select
                    :value="sortOrder"
                    class="w-full rounded-xl border border-gray-300 px-4 py-2.5 text-sm outline-none transition focus:border-gray-900 focus:ring-2 focus:ring-gray-200"
                    @change="handleSortOrderChange"
                >
                    <option value="asc">Ascending</option>
                    <option value="desc">Descending</option>
                </select>
            </div>

            <div class="flex items-end">
                <button
                    type="button"
                    class="w-full rounded-xl border border-gray-300 px-4 py-2.5 text-sm font-medium text-gray-700 transition hover:bg-gray-50"
                    @click="$emit('reset')"
                >
                    Reset filters
                </button>
            </div>
        </div>
    </div>
</template>

<script lang="ts">
import { defineComponent } from "vue"
import type { Brand } from "../../types/brand"
import type { Vendor } from "../../types/vendor"
import type { ProductFamily } from "../../types/productFamily"
import type { ProductSortBy, ProductStatus, SortOrder } from "../../types/product"

export default defineComponent({
    name: "ProductFilters",

    props: {
        search: {
            type: String,
            required: true
        },
        brandId: {
            type: String,
            default: null
        },
        vendorId: {
            type: String,
            default: null
        },
        productFamilyId: {
            type: String,
            default: null
        },
        status: {
            type: String as () => ProductStatus | "",
            default: ""
        },
        sortBy: {
            type: String as () => ProductSortBy,
            required: true
        },
        sortOrder: {
            type: String as () => SortOrder,
            required: true
        },
        brands: {
            type: Array as () => Brand[],
            required: true
        },
        vendors: {
            type: Array as () => Vendor[],
            required: true
        },
        productFamilies: {
            type: Array as () => ProductFamily[],
            required: true
        }
    },

    emits: [
        "update:search",
        "update:brandId",
        "update:vendorId",
        "update:productFamilyId",
        "update:status",
        "update:sortBy",
        "update:sortOrder",
        "reset"
    ],

    methods: {
        handleSearchInput(event: Event) {
            const target = event.target as HTMLInputElement
            this.$emit("update:search", target.value)
        },

        handleBrandChange(event: Event) {
            const target = event.target as HTMLSelectElement
            this.$emit("update:brandId", target.value || null)
        },

        handleVendorChange(event: Event) {
            const target = event.target as HTMLSelectElement
            this.$emit("update:vendorId", target.value || null)
        },

        handleProductFamilyChange(event: Event) {
            const target = event.target as HTMLSelectElement
            this.$emit("update:productFamilyId", target.value || null)
        },

        handleStatusChange(event: Event) {
            const target = event.target as HTMLSelectElement
            this.$emit("update:status", target.value || null)
        },

        handleSortByChange(event: Event) {
            const target = event.target as HTMLSelectElement
            this.$emit("update:sortBy", target.value)
        },

        handleSortOrderChange(event: Event) {
            const target = event.target as HTMLSelectElement
            this.$emit("update:sortOrder", target.value)
        }
    }
})
</script>