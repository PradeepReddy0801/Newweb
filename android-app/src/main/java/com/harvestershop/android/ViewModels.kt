package com.harvestershop.android

import android.app.Application
import androidx.lifecycle.AndroidViewModel
import androidx.lifecycle.LiveData
import androidx.lifecycle.MutableLiveData
import androidx.lifecycle.viewModelScope
import kotlinx.coroutines.launch

class ProductViewModel(application: Application) : AndroidViewModel(application) {
    private val apiService = retrofit.getApiService(application)

    private val _products = MutableLiveData<List<Product>>()
    val products: LiveData<List<Product>> = _products

    private val _categories = MutableLiveData<List<Category>>()
    val categories: LiveData<List<Category>> = _categories

    private val _loading = MutableLiveData<Boolean>()
    val loading: LiveData<Boolean> = _loading

    private val _error = MutableLiveData<String?>()
    val error: LiveData<String?> = _error

    fun loadProducts(category: Int? = null, search: String? = null) {
        _loading.value = true
        viewModelScope.launch {
            try {
                val response = apiService.getProducts(category = category, search = search)
                val productList = when {
                    response.containsKey("results") -> {
                        @Suppress("UNCHECKED_CAST")
                        response["results"] as List<Product>
                    }
                    else -> {
                        @Suppress("UNCHECKED_CAST")
                        response as? List<Product> ?: emptyList()
                    }
                }
                _products.postValue(productList)
                _error.postValue(null)
            } catch (e: Exception) {
                _error.postValue(e.message ?: "Error loading products")
            } finally {
                _loading.postValue(false)
            }
        }
    }

    fun loadCategories() {
        viewModelScope.launch {
            try {
                val data = apiService.getCategories()
                _categories.postValue(data)
            } catch (e: Exception) {
                _error.postValue(e.message ?: "Error loading categories")
            }
        }
    }

    fun loadFeaturedProducts() {
        _loading.value = true
        viewModelScope.launch {
            try {
                val data = apiService.getFeaturedProducts()
                _products.postValue(data)
                _error.postValue(null)
            } catch (e: Exception) {
                _error.postValue(e.message ?: "Error loading featured products")
            } finally {
                _loading.postValue(false)
            }
        }
    }
}

class CartViewModel(application: Application) : AndroidViewModel(application) {
    private val apiService = retrofit.getApiService(application)

    private val _cart = MutableLiveData<Cart>()
    val cart: LiveData<Cart> = _cart

    private val _loading = MutableLiveData<Boolean>()
    val loading: LiveData<Boolean> = _loading

    private val _error = MutableLiveData<String?>()
    val error: LiveData<String?> = _error

    fun loadCart() {
        _loading.value = true
        viewModelScope.launch {
            try {
                val data = apiService.getCart()
                _cart.postValue(data)
                _error.postValue(null)
            } catch (e: Exception) {
                _error.postValue(e.message ?: "Error loading cart")
            } finally {
                _loading.postValue(false)
            }
        }
    }

    fun addToCart(productId: Int, quantity: Int = 1) {
        viewModelScope.launch {
            try {
                val updatedCart = apiService.addToCart(AddToCartRequest(productId, quantity))
                _cart.postValue(updatedCart)
            } catch (e: Exception) {
                _error.postValue(e.message ?: "Error adding to cart")
            }
        }
    }

    fun removeFromCart(cartItemId: Int) {
        viewModelScope.launch {
            try {
                val updatedCart = apiService.removeFromCart(RemoveFromCartRequest(cartItemId))
                _cart.postValue(updatedCart)
            } catch (e: Exception) {
                _error.postValue(e.message ?: "Error removing from cart")
            }
        }
    }

    fun clearCart() {
        viewModelScope.launch {
            try {
                val updatedCart = apiService.clearCart()
                _cart.postValue(updatedCart)
            } catch (e: Exception) {
                _error.postValue(e.message ?: "Error clearing cart")
            }
        }
    }
}
