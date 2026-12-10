package com.atlas.ai.ui.onboarding

import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.clickable
import androidx.compose.foundation.layout.*
import androidx.compose.foundation.lazy.grid.GridCells
import androidx.compose.foundation.lazy.grid.LazyVerticalGrid
import androidx.compose.foundation.lazy.grid.items
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.foundation.text.BasicTextField
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.filled.Search
import androidx.compose.material3.*
import androidx.compose.runtime.*
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.graphics.Brush
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp

@Composable
fun AtlasLanguageSelectionScreen(
    onLanguageSelected: (String) -> Unit
) {
    var searchText by remember { mutableStateOf("") }
    var selectedLanguage by remember { mutableStateOf("") }

    // A comprehensive list of languages for the user to choose from
    val allLanguages = listOf(
        "English", "Yoruba", "Igbo", "Hausa", "Pidgin", "Swahili", "Amharic", "Zulu",
        "Spanish", "French", "German", "Portuguese", "Italian", "Russian", "Dutch",
        "Mandarin", "Cantonese", "Japanese", "Korean", "Hindi", "Bengali", "Tamil",
        "Arabic", "Hebrew", "Turkish", "Persian", "Greek", "Polish", "Ukrainian"
    )

    // Filter the list based on what the user types in the search bar
    val filteredLanguages = allLanguages.filter { 
        it.contains(searchText, ignoreCase = true) 
    }

    Box(
        modifier = Modifier
            .fillMaxSize()
            .background(
                Brush.verticalGradient(
                    colors = listOf(Color(0xFF07101C), Color(0xFF10283A), Color(0xFF07111F))
                )
            )
    ) {
        Column(
            modifier = Modifier
                .fillMaxSize()
                .padding(24.dp),
            horizontalAlignment = Alignment.CenterHorizontally
        ) {
            Spacer(modifier = Modifier.height(40.dp))

            // Header
            Text(
                text = "Select Your Language",
                color = Color(0xFFE5C477), // ATLAS Gold
                fontSize = 28.sp,
                fontWeight = FontWeight.Bold
            )
            Spacer(modifier = Modifier.height(8.dp))
            Text(
                text = "Choose the language you want to use with ATLAS.",
                color = Color(0xFF9BAABD),
                fontSize = 14.sp,
                textAlign = TextAlign.Center
            )

            Spacer(modifier = Modifier.height(30.dp))

            // Search Bar
            Row(
                modifier = Modifier
                    .fillMaxWidth()
                    .height(55.dp)
                    .background(Color(0xFF192C3D), RoundedCornerShape(30.dp))
                    .border(1.dp, Color(0xFF263746), RoundedCornerShape(30.dp))
                    .padding(horizontal = 16.dp),
                verticalAlignment = Alignment.CenterVertically
            ) {
                Icon(
                    imageVector = Icons.Default.Search,
                    contentDescription = "Search",
                    tint = Color(0xFF9BAABD)
                )
                Spacer(modifier = Modifier.width(12.dp))
                BasicTextField(
                    value = searchText,
                    onValueChange = { searchText = it },
                    singleLine = true,
                    modifier = Modifier.weight(1f),
                    textStyle = androidx.compose.ui.text.TextStyle(
                        color = Color.White,
                        fontSize = 16.sp
                    ),
                    decorationBox = { innerTextField ->
                        Box {
                            if (searchText.isEmpty()) {
                                Text("Search for your language...", color = Color(0xFF9BAABD), fontSize = 15.sp)
                            }
                            innerTextField()
                        }
                    }
                )
            }

            Spacer(modifier = Modifier.height(24.dp))

            // Language Grid
            LazyVerticalGrid(
                columns = GridCells.Fixed(2),
                horizontalArrangement = Arrangement.spacedBy(12.dp),
                verticalArrangement = Arrangement.spacedBy(12.dp),
                modifier = Modifier.weight(1f)
            ) {
                items(filteredLanguages) { language ->
                    val isSelected = selectedLanguage == language
                    
                    Box(
                        modifier = Modifier
                            .fillMaxWidth()
                            .height(55.dp)
                            .background(
                                if (isSelected) Color(0x33E5C477) else Color(0xFF192C3D),
                                RoundedCornerShape(12.dp)
                            )
                            .border(
                                1.dp,
                                if (isSelected) Color(0xFFE5C477) else Color(0xFF263746),
                                RoundedCornerShape(12.dp)
                            )
                            .clickable { selectedLanguage = language },
                        contentAlignment = Alignment.Center
                    ) {
                        Text(
                            text = language,
                            color = if (isSelected) Color(0xFFE5C477) else Color.White,
                            fontWeight = if (isSelected) FontWeight.Bold else FontWeight.Normal,
                            fontSize = 15.sp
                        )
                    }
                }
            }

            Spacer(modifier = Modifier.height(16.dp))

            // Continue Button
            Button(
                onClick = { 
                    if (selectedLanguage.isNotEmpty()) {
                        onLanguageSelected(selectedLanguage) 
                    }
                },
                modifier = Modifier
                    .fillMaxWidth()
                    .height(56.dp),
                colors = ButtonDefaults.buttonColors(
                    containerColor = if (selectedLanguage.isNotEmpty()) Color(0xFFE5C477) else Color(0xFF263746)
                ),
                shape = RoundedCornerShape(16.dp),
                enabled = selectedLanguage.isNotEmpty() // Disabled until they pick one
            ) {
                Text(
                    text = if (selectedLanguage.isEmpty()) "Select a Language" else "Continue in $selectedLanguage",
                    color = if (selectedLanguage.isNotEmpty()) Color(0xFF07111F) else Color(0xFF9BAABD),
                    fontWeight = FontWeight.Bold,
                    fontSize = 16.sp
                )
            }
        }
    }
}
