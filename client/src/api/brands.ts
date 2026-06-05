import { host } from "./index"
import type { Brand, BrandCreatePayload } from "../types/brand"

export const getBrands = async (): Promise<Brand[]> => {
    const { data } = await host.get<Brand[]>("/brands")
    return data
}

export const createBrand = async (payload: BrandCreatePayload): Promise<Brand> => {
    const { data } = await host.post<Brand>("/brands", payload)
    return data
}