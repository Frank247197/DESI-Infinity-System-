package com.atlas.ai.data

import retrofit2.http.Body
import retrofit2.http.GET
import retrofit2.http.POST

// Data classes for the API
data class QueryRequest(val user_id: String, val query_text: String, val target_domain: String)
data class QueryResponse(val status: String, val message: String, val response: String)
data class HealthResponse(val status: String, val database: String, val ai_core: String)

// The Retrofit Interface
interface AtlasApiService {
    @GET("health")
    suspend fun checkHealth(): HealthResponse

    @POST("query")
    suspend fun sendQuery(@Body request: QueryRequest): QueryResponse
}
