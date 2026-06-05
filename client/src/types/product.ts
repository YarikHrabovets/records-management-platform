import type { Brand } from "./brand"
import type { Vendor } from "./vendor"
import type { ProductFamily } from "./productFamily"

export type ProductStatus = "active" | "inactive" | "draft"

export type ProductSortBy = "name" | "sku" | "inventory_quantity" | "price" | "status"

export type SortOrder = "asc" | "desc"

export interface Product {
    id: string
    name: string
    sku: string
    description: string | null
    inventory_quantity: number
    price: number | null
    image_url: string | null
    status: ProductStatus
    product_family_id: string | null
    brand_id: string | null
    vendor_id: string | null
    product_family: ProductFamily | null
    brand: Brand | null
    vendor: Vendor | null
}

export interface ProductListResponse {
    items: Product[]
    total: number
    page: number
    limit: number
}

export interface ProductQueryParams {
    search?: string
    brand_id?: string
    vendor_id?: string
    product_family_id?: string
    status?: ProductStatus
    page?: number
    limit?: number
    sort_by?: ProductSortBy
    sort_order?: SortOrder
}

export interface ProductCreateForm {
    name: string
    sku: string
    description: string
    inventory_quantity: number
    price: number | null
    status: ProductStatus
    product_family_id: string | null
    brand_id: string | null
    vendor_id: string | null
    image: File | null
}