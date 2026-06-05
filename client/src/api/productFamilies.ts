import { host } from "./index"
import type { ProductFamily, ProductFamilyCreatePayload } from "../types/productFamily"

export const getProductFamilies = async (): Promise<ProductFamily[]>  => {
    const { data } = await host.get<ProductFamily[]>("/product-families")
    return data
}

export const createProductFamily = async (payload: ProductFamilyCreatePayload): Promise<ProductFamily> => {
    const { data } = await host.post<ProductFamily>("/product-families", payload)
    return data
}