<template>
    <div
        v-if="open"
        class="fixed inset-0 z-50 flex items-center justify-center bg-black/50 px-4"
        @click.self="$emit('close')"
    >
        <div class="max-h-[90vh] w-full max-w-3xl overflow-y-auto rounded-2xl bg-white shadow-xl">
            <div class="flex items-start justify-between border-b border-gray-200 px-6 py-5">
                <div>
                    <h2 class="text-xl font-semibold text-gray-900">
                        Create product
                    </h2>

                    <p class="mt-1 text-sm text-gray-500">
                        Add a new product with relations and optional image
                    </p>
                </div>

                <button
                    type="button"
                    class="rounded-lg p-2 text-gray-400 transition hover:bg-gray-100 hover:text-gray-700"
                    @click="$emit('close')"
                >
                    x
                </button>
            </div>

            <form class="space-y-5 px-6 py-5" @submit.prevent="submitForm">
                <div class="grid grid-cols-1 gap-4 md:grid-cols-2">
                    <div>
                        <label class="mb-1 block text-sm font-medium text-gray-700">
                            Product name
                        </label>

                        <input
                            v-model="form.name"
                            type="text"
                            required
                            placeholder="iPhone 15 Pro"
                            class="w-full rounded-xl border border-gray-300 px-4 py-2.5 text-sm outline-none transition focus:border-gray-900 focus:ring-2 focus:ring-gray-200"
                        />
                    </div>

                    <div>
                        <label class="mb-1 block text-sm font-medium text-gray-700">
                            SKU
                        </label>

                        <input
                            v-model="form.sku"
                            type="text"
                            required
                            placeholder="IPH-15-PRO"
                            class="w-full rounded-xl border border-gray-300 px-4 py-2.5 text-sm outline-none transition focus:border-gray-900 focus:ring-2 focus:ring-gray-200"
                        />
                    </div>

                    <div>
                        <label class="mb-1 block text-sm font-medium text-gray-700">
                            Brand
                        </label>

                        <select
                            v-model="form.brand_id"
                            class="w-full rounded-xl border border-gray-300 px-4 py-2.5 text-sm outline-none transition focus:border-gray-900 focus:ring-2 focus:ring-gray-200"
                        >
                            <option :value="null">No brand</option>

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
                            v-model="form.vendor_id"
                            class="w-full rounded-xl border border-gray-300 px-4 py-2.5 text-sm outline-none transition focus:border-gray-900 focus:ring-2 focus:ring-gray-200"
                        >
                            <option :value="null">No vendor</option>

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
                            Product family
                        </label>

                        <select
                            v-model="form.product_family_id"
                            class="w-full rounded-xl border border-gray-300 px-4 py-2.5 text-sm outline-none transition focus:border-gray-900 focus:ring-2 focus:ring-gray-200"
                        >
                            <option :value="null">No family</option>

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
                            Status
                        </label>

                        <select
                            v-model="form.status"
                            class="w-full rounded-xl border border-gray-300 px-4 py-2.5 text-sm outline-none transition focus:border-gray-900 focus:ring-2 focus:ring-gray-200"
                        >
                            <option value="active">Active</option>
                            <option value="inactive">Inactive</option>
                            <option value="draft">Draft</option>
                        </select>
                    </div>

                    <div>
                        <label class="mb-1 block text-sm font-medium text-gray-700">
                            Inventory
                        </label>

                        <input
                            v-model.number="form.inventory_quantity"
                            type="number"
                            min="0"
                            class="w-full rounded-xl border border-gray-300 px-4 py-2.5 text-sm outline-none transition focus:border-gray-900 focus:ring-2 focus:ring-gray-200"
                        />
                    </div>

                    <div>
                        <label class="mb-1 block text-sm font-medium text-gray-700">
                            Price in cents
                        </label>

                        <input
                            v-model.number="form.price"
                            type="number"
                            min="0"
                            placeholder="2999"
                            class="w-full rounded-xl border border-gray-300 px-4 py-2.5 text-sm outline-none transition focus:border-gray-900 focus:ring-2 focus:ring-gray-200"
                        />
                    </div>
                </div>

                <div>
                    <label class="mb-1 block text-sm font-medium text-gray-700">
                        Description
                    </label>

                    <textarea
                        v-model="form.description"
                        rows="3"
                        placeholder="Short product description"
                        class="w-full rounded-xl border border-gray-300 px-4 py-2.5 text-sm outline-none transition focus:border-gray-900 focus:ring-2 focus:ring-gray-200"
                    ></textarea>
                </div>

                <div>
                    <label class="mb-1 block text-sm font-medium text-gray-700">
                        Image
                    </label>

                    <input
                        type="file"
                        accept="image/*"
                        class="w-full rounded-xl border border-dashed border-gray-300 px-4 py-3 text-sm text-gray-600"
                        @change="handleImageChange"
                    />
                </div>

                <div
                    v-if="error"
                    class="rounded-xl bg-red-50 px-4 py-3 text-sm text-red-700"
                >
                    {{ error }}
                </div>

                <div class="flex justify-end gap-3 border-t border-gray-200 pt-5">
                    <button
                        type="button"
                        class="rounded-xl border border-gray-300 px-5 py-2.5 text-sm font-medium text-gray-700 transition hover:bg-gray-50"
                        @click="$emit('close')"
                    >
                        Cancel
                    </button>

                    <button
                        type="submit"
                        :disabled="submitting"
                        class="rounded-xl bg-gray-900 px-5 py-2.5 text-sm font-semibold text-white transition hover:bg-gray-800 disabled:cursor-not-allowed disabled:opacity-60"
                    >
                        {{ submitting ? "Creating..." : "Create product" }}
                    </button>
                </div>
            </form>
        </div>
    </div>
</template>

<script lang="ts">
import { defineComponent } from "vue"
import { createProduct } from "../../api/products"
import type { Brand } from "../../types/brand"
import type { Vendor } from "../../types/vendor"
import type { ProductFamily } from "../../types/productFamily"
import type { ProductCreateForm } from "../../types/product"

export default defineComponent({
    name: "ProductCreateModal",

    props: {
        open: {
            type: Boolean,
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

    emits: ["close", "created"],

    data() {
        return {
            submitting: false,
            error: "",
            form: {
                name: "",
                sku: "",
                description: "",
                inventory_quantity: 0,
                price: null,
                status: "active",
                product_family_id: null,
                brand_id: null,
                vendor_id: null,
                image: null
            } as ProductCreateForm
        }
    },

    methods: {
        handleImageChange(event: Event) {
            const target = event.target as HTMLInputElement
            this.form.image = target.files?.[0] || null
        },

        resetForm() {
            this.form = {
                name: "",
                sku: "",
                description: "",
                inventory_quantity: 0,
                price: null,
                status: "active",
                product_family_id: null,
                brand_id: null,
                vendor_id: null,
                image: null
            }

            this.error = ""
        },

        async submitForm() {
            this.submitting = true
            this.error = ""

            try {
                await createProduct(this.form)
                this.resetForm()
                this.$emit("created")
            } catch {
                this.error = "Failed to create product"
            } finally {
                this.submitting = false
            }
        }
    }
})
</script>