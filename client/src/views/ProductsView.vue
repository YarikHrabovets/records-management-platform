<template>
    <div class="min-h-screen bg-gray-100">
        <div class="mx-auto max-w-7xl px-6 py-8">
            <div class="mb-8 flex flex-col justify-between gap-4 md:flex-row md:items-center">
                <div>
                    <p class="text-sm font-medium uppercase tracking-wider text-gray-500">
                        Records Management
                    </p>

                    <h1 class="mt-2 text-3xl font-bold text-gray-900">
                        Product Dashboard
                    </h1>

                    <p class="mt-2 text-gray-500">
                        Manage product records, inventory data, vendors and brands
                    </p>
                </div>

                <button
                    type="button"
                    class="rounded-xl bg-gray-900 px-5 py-3 text-sm font-semibold text-white shadow-sm transition hover:bg-gray-800"
                    @click="showCreateForm = true"
                >
                    Add product
                </button>
            </div>

            <div class="mb-6 grid grid-cols-1 gap-4 md:grid-cols-4">
                <div class="rounded-2xl border border-gray-200 bg-white p-5 shadow-sm">
                    <p class="text-sm text-gray-500">Total records</p>
                    <p class="mt-2 text-2xl font-bold text-gray-900">{{ total }}</p>
                </div>

                <div class="rounded-2xl border border-gray-200 bg-white p-5 shadow-sm">
                    <p class="text-sm text-gray-500">Brands</p>
                    <p class="mt-2 text-2xl font-bold text-gray-900">{{ brands.length }}</p>
                </div>

                <div class="rounded-2xl border border-gray-200 bg-white p-5 shadow-sm">
                    <p class="text-sm text-gray-500">Vendors</p>
                    <p class="mt-2 text-2xl font-bold text-gray-900">{{ vendors.length }}</p>
                </div>

                <div class="rounded-2xl border border-gray-200 bg-white p-5 shadow-sm">
                    <p class="text-sm text-gray-500">Families</p>
                    <p class="mt-2 text-2xl font-bold text-gray-900">{{ productFamilies.length }}</p>
                </div>
            </div>

            <ProductCreateModal
                :open="showCreateForm"
                :brands="brands"
                :vendors="vendors"
                :product-families="productFamilies"
                @close="showCreateForm = false"
                @created="handleProductCreated"
            />

            <div class="mb-6">
                <ProductFilters
                    :search="filters.search"
                    :brand-id="filters.brand_id"
                    :vendor-id="filters.vendor_id"
                    :product-family-id="filters.product_family_id"
                    :status="filters.status"
                    :sort-by="filters.sort_by"
                    :sort-order="filters.sort_order"
                    :brands="brands"
                    :vendors="vendors"
                    :product-families="productFamilies"
                    @update:search="updateSearch"
                    @update:brand-id="updateBrandId"
                    @update:vendor-id="updateVendorId"
                    @update:product-family-id="updateProductFamilyId"
                    @update:status="updateStatus"
                    @update:sort-by="updateSortBy"
                    @update:sort-order="updateSortOrder"
                    @reset="resetFilters"
                />
            </div>

            <ProductTable
                :products="products"
                :loading="loading"
                :total="total"
                :page="filters.page"
                :limit="filters.limit"
                @change-page="changePage"
            />
        </div>
    </div>
</template>

<script lang="ts">
import { defineComponent } from "vue"
import ProductFilters from "../components/products/ProductFilters.vue"
import ProductTable from "../components/products/ProductTable.vue"
import ProductCreateModal from "../components/products/ProductCreateModal.vue"
import { getProducts } from "../api/products"
import { getBrands } from "../api/brands"
import { getVendors } from "../api/vendors"
import { getProductFamilies } from "../api/productFamilies"
import type {Product, ProductQueryParams, ProductSortBy, ProductStatus, SortOrder} from "../types/product"
import type { Brand } from "../types/brand"
import type { Vendor } from "../types/vendor"
import type { ProductFamily } from "../types/productFamily"

export default defineComponent({
    name: "ProductsView",

    components: {
        ProductFilters,
        ProductTable,
        ProductCreateModal
    },

    data() {
        return {
            products: [] as Product[],
            brands: [] as Brand[],
            vendors: [] as Vendor[],
            productFamilies: [] as ProductFamily[],
            total: 0,
            loading: false,
            showCreateForm: false,
            searchTimeout: null as number | null,
            filters: {
                search: "",
                brand_id: undefined,
                vendor_id: undefined,
                product_family_id: undefined,
                status: undefined,
                page: 1,
                limit: 10,
                sort_by: "name",
                sort_order: "asc"
            } as ProductQueryParams
        }
    },

    methods: {
        async fetchProducts() {
            this.loading = true

            try {
                const data = await getProducts({
                    ...this.filters,
                    search: this.filters.search || undefined
                })

                this.products = data.items
                this.total = data.total
            } finally {
                this.loading = false
            }
        },

        async fetchFilterOptions() {
            const [brands, vendors, productFamilies] = await Promise.all([
                getBrands(),
                getVendors(),
                getProductFamilies()
            ])

            this.brands = brands
            this.vendors = vendors
            this.productFamilies = productFamilies
        },

        updateSearch(value: string) {
            this.filters.search = value
            this.filters.page = 1

            if (this.searchTimeout) {
                window.clearTimeout(this.searchTimeout)
            }

            this.searchTimeout = window.setTimeout(() => {
                this.fetchProducts()
            }, 500)
        },

        updateBrandId(value: string | null) {
            this.filters.brand_id = value || undefined
            this.filters.page = 1
            this.fetchProducts()
        },

        updateVendorId(value: string | null) {
            this.filters.vendor_id = value || undefined
            this.filters.page = 1
            this.fetchProducts()
        },

        updateProductFamilyId(value: string | null) {
            this.filters.product_family_id = value || undefined
            this.filters.page = 1
            this.fetchProducts()
        },

        updateStatus(value: ProductStatus | null) {
            this.filters.status = value || undefined
            this.filters.page = 1
            this.fetchProducts()
        },

        updateSortBy(value: ProductSortBy) {
            this.filters.sort_by = value
            this.filters.page = 1
            this.fetchProducts()
        },

        updateSortOrder(value: SortOrder) {
            this.filters.sort_order = value
            this.filters.page = 1
            this.fetchProducts()
        },

        changePage(page: number) {
            this.filters.page = page
            this.fetchProducts()
        },

        resetFilters() {
            this.filters = {
                search: "",
                brand_id: undefined,
                vendor_id: undefined,
                product_family_id: undefined,
                status: undefined,
                page: 1,
                limit: 10,
                sort_by: "name",
                sort_order: "asc"
            }

            this.fetchProducts()
        },

        handleProductCreated() {
            this.showCreateForm = false
            this.fetchProducts()
        }
    },

    async mounted() {
        await this.fetchFilterOptions()
        await this.fetchProducts()
    }
})
</script>