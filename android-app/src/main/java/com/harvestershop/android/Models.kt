package com.harvestershop.android

data class Product(
    val id: Int,
    val name: String,
    val description: String,
    val price: Double,
    val brand: String,
    val model_number: String,
    val condition: String,
    val stock: Int,
    val sku: String,
    val image: String,
    val category: Int,
    val category_name: String
)

data class Category(
    val id: Int,
    val name: String,
    val description: String,
    val image: String?
)

data class CartItem(
    val id: Int,
    val product: Int,
    val product_details: Product,
    val quantity: Int
)

data class Cart(
    val id: Int,
    val items: List<CartItem>,
    val updated_at: String
)

data class Order(
    val id: Int,
    val order_number: String,
    val status: String,
    val total_amount: Double,
    val tax: Double,
    val shipping_cost: Double,
    val items: List<OrderItem>,
    val created_at: String
)

data class OrderItem(
    val id: Int,
    val product: Int,
    val product_name: String,
    val quantity: Int,
    val price: Double
)

data class ApiResponse<T>(
    val data: T,
    val message: String? = null
)
