package com.atlas.ai.data

import retrofit2.Retrofit
import retrofit2.converter.gson.GsonConverterFactory

object AtlasRetrofitInstance {
    // If running on an Android Emulator, 10.0.2.2 points to your computer's localhost
    // If running on a physical phone, put your computer's Wi-Fi IP address here
    private const val BASE_URL = "http://10.0.2.2:8000/"

    val api: AtlasApiService by lazy {
        Retrofit.Builder()
            .baseUrl(BASE_URL)
            .addConverterFactory(GsonConverterFactory.create())
            .build()
            .create(AtlasApiService::class.java)
    }
}
