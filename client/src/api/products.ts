import { host } from "./index"
import type { Product, ProductCreateForm, ProductListResponse, ProductQueryParams } from "../types/product"

export const getProducts = async (params: ProductQueryParams): Promise<ProductListResponse> => {
    const { data } = await host.get<ProductListResponse>("/products", {params})
    return data
}

export const createProduct = async (form: ProductCreateForm): Promise<Product> => {
    const formData = new FormData()

    formData.append("name", form.name)
    formData.append("sku", form.sku)
    formData.append("description", form.description)
    formData.append("inventory_quantity", String(form.inventory_quantity))
    formData.append("status", form.status)

    if (form.price) {
        formData.append("price", String(form.price))
    }

    if (form.product_family_id) {
        formData.append("product_family_id", form.product_family_id)
    }

    if (form.brand_id) {
        formData.append("brand_id", form.brand_id)
    }

    if (form.vendor_id) {
        formData.append("vendor_id", form.vendor_id)
    }

    if (form.image) {
        formData.append("image", form.image)
    }

    const { data } = await host.post<Product>("/products", formData)
    return data
}