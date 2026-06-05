import { host } from "./index"
import type { Vendor, VendorCreatePayload } from "../types/vendor"

export const getVendors = async (): Promise<Vendor[]> => {
    const { data } = await host.get<Vendor[]>("/vendors")
    return data
}

export const createVendor = async (payload: VendorCreatePayload): Promise<Vendor> => {
    const { data } = await host.post<Vendor>("/vendors", payload)
    return data
}