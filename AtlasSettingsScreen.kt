package com.atlas.ai.ui.settings

import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.clickable
import androidx.compose.foundation.layout.*
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material3.*
import androidx.compose.runtime.*
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp

@Composable
fun AtlasSettingsScreen() {
    var selectedLanguage by remember { mutableStateOf("English") }
    var selectedChatColor by remember { mutableStateOf(Color(0xFF55DDF5)) }

    val languages = listOf("English", "Yoruba", "Igbo", "Hausa", "French", "Spanish", "Arabic", "Mandarin")
    val chatColors = listOf(Color(0xFF55DDF5), Color(0xFFE5C477), Color(0xFFFF777E), Color(0xFFD68AFF), Color(0xFF79E7D2))

    Column(
        modifier = Modifier
            .fillMaxSize()
            .background(Color(0xFF07111F))
            .padding(24.dp)
    ) {
        Text("Settings", color = Color(0xFFE5C477), fontSize = 28.sp, fontWeight = FontWeight.Bold)
        Spacer(modifier = Modifier.height(30.dp))

        // Language Selection
        Text("Language Detection & Setup", color = Color.White, fontSize = 18.sp, fontWeight = FontWeight.Bold)
        Spacer(modifier = Modifier.height(12.dp))
        
        // Simple dropdown simulation for languages
        var expanded by remember { mutableStateOf(false) }
        Box {
            Button(
                onClick = { expanded = true },
                colors = ButtonDefaults.buttonColors(containerColor = Color(0xFF192C3D)),
                modifier = Modifier.fillMaxWidth()
            ) {
                Text("Selected: $selectedLanguage", color = Color.White)
            }
            DropdownMenu(
                expanded = expanded,
                onDismissRequest = { expanded = false },
                modifier = Modifier.background(Color(0xFF192C3D))
            ) {
                languages.forEach { lang ->
                    DropdownMenuItem(
                        text = { Text(lang, color = Color.White) },
                        onClick = {
                            selectedLanguage = lang
                            expanded = false
                        }
                    )
                }
            }
        }

        Spacer(modifier = Modifier.height(40.dp))

        // Chat Box Customization
        Text("Chat Box Color Theme", color = Color.White, fontSize = 18.sp, fontWeight = FontWeight.Bold)
        Spacer(modifier = Modifier.height(12.dp))
        
        Row(
            horizontalArrangement = Arrangement.spacedBy(16.dp)
        ) {
            chatColors.forEach { color ->
                Box(
                    modifier = Modifier
                        .size(50.dp)
                        .background(color, CircleShape)
                        .border(
                            width = if (selectedChatColor == color) 3.dp else 0.dp,
                            color = Color.White,
                            shape = CircleShape
                        )
                        .clickable { selectedChatColor = color }
                )
            }
        }
        
        Spacer(modifier = Modifier.height(24.dp))
        
        // Preview of the chat bubble
        Box(
            modifier = Modifier
                .fillMaxWidth(0.7f)
                .background(selectedChatColor.copy(alpha = 0.2f), RoundedCornerShape(16.dp))
                .border(1.dp, selectedChatColor, RoundedCornerShape(16.dp))
                .padding(16.dp)
        ) {
            Text("This is how your chat bubble will look.", color = Color.White)
        }
    }
}
