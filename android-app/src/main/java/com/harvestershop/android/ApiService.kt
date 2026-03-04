package com.harvestershop.android

import retrofit2.http.*

interface ApiService {
    
    // Products
    @GET("products/")
    suspend fun getProducts(
        @Query("category") category: Int? = null,
        @Query("search") search: String? = null,
        @Query("page") page: Int = 1
    ): Map<String, Any>

    @GET("products/{id}/")
    suspend fun getProduct(@Path("id") id: Int): Product

    @GET("products/featured/")
    suspend fun getFeaturedProducts(): List<Product>

    // Categories
    @GET("categories/")
    suspend fun getCategories(): List<Category>

    // Cart
    @GET("cart/")
    suspend fun getCart(): Cart

    @POST("cart/add_item/")
    suspend fun addToCart(@Body request: AddToCartRequest): Cart

    @POST("cart/remove_item/")
    suspend fun removeFromCart(@Body request: RemoveFromCartRequest): Cart

    @POST("cart/update_item/")
    suspend fun updateCartItem(@Body request: UpdateCartItemRequest): Cart

    @POST("cart/clear/")
    suspend fun clearCart(): Cart

    // Orders
    @GET("orders/")
    suspend fun getOrders(): List<Order>

    @GET("orders/{id}/")
    suspend fun getOrder(@Path("id") id: Int): Order

    @POST("orders/create_from_cart/")
    suspend fun createOrder(@Body shippingData: CreateOrderRequest): Order
}

data class AddToCartRequest(
    val product_id: Int,
    val quantity: Int = 1
)

data class RemoveFromCartRequest(
    val cart_item_id: Int
)

data class UpdateCartItemRequest(
    val cart_item_id: Int,
    val quantity: Int
)

data class CreateOrderRequest(
    val address: String,
    val city: String,
    val state: String,
    val zip_code: String
)
