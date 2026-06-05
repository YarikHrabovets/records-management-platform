export interface ApiError {
    detail: string
}

export interface ValidationErrorItem {
    loc: Array<string | number>
    msg: string
    type: string
}

export interface ValidationErrorResponse {
    detail: ValidationErrorItem[]
}