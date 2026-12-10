package com.atlas.ai.ui.home

import androidx.compose.foundation.*
import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.layout.*
import androidx.compose.foundation.lazy.grid.*
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.foundation.text.BasicTextField
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.filled.*
import androidx.compose.material3.*
import androidx.compose.runtime.*
import androidx.compose.ui.*
import androidx.compose.ui.draw.*
import androidx.compose.ui.graphics.*
import androidx.compose.ui.graphics.vector.ImageVector
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.unit.*
import androidx.compose.ui.platform.LocalContext
import android.widget.Toast

private val AtlasBackground = Color(0xFF07111F)
private val AtlasGold = Color(0xFFE5C477)
private val AtlasCyan = Color(0xFF55DDF5)
private val AtlasMuted = Color(0xFF9BAABD)

data class AtlasFeature(
    val title: String,
    val subtitle: String = "",
    val icon: ImageVector,
    val color: Color
)

private val atlasFeatures = listOf(
    AtlasFeature("Study AI", "(50 Professors)", Icons.Default.School, Color(0xFF55B9FF)),
    AtlasFeature("Research & Science", "", Icons.Default.Science, Color(0xFF55E5E0)),
    AtlasFeature("Medicine & Health", "(RemoteCare)", Icons.Default.MedicalServices, Color(0xFFFF777E)),
    AtlasFeature("Business & Finance", "", Icons.Default.TrendingUp, Color(0xFFFFC66D)),
    AtlasFeature("Engineering & Tech", "", Icons.Default.Build, Color(0xFFE5C477)),
    AtlasFeature("Creative Studio", "", Icons.Default.Palette, Color(0xFFD68AFF)),
    AtlasFeature("Workspace", "(Projects)", Icons.Default.Folder, Color(0xFF79E7D2)),
    AtlasFeature("Marketplace", "", Icons.Default.ShoppingCart, Color(0xFF55DDF5)),
    AtlasFeature("Careers & Opps", "", Icons.Default.Work, Color(0xFFB8A6FF)),
    AtlasFeature("Knowledge Graph", "", Icons.Default.Share, Color(0xFFC28AFF)),
    AtlasFeature("Security Center", "", Icons.Default.Security, Color(0xFFE5D47A)),
    AtlasFeature("3D & AR Lab", "", Icons.Default.ViewInAr, Color(0xFF55DDF5))
)

@Composable
fun AtlasHomeScreen(
    userName: String = "Franklin Obunezi",
    onFeatureClick: (String) -> Unit = {},
    onNavigationClick: (String) -> Unit = {}
) {
    val context = LocalContext.current
    var searchText by remember { mutableStateOf("") }
    var selectedNavigation by remember { mutableStateOf("Home") }

    fun showMessage(message: String) {
        Toast.makeText(context, message, Toast.LENGTH_SHORT).show()
    }

    Box(
        modifier = Modifier
            .fillMaxSize()
            .background(
                Brush.verticalGradient(
                    colors = listOf(
                        Color(0xFF07101C),
                        Color(0xFF10283A),
                        Color(0xFF07111F)
                    )
                )
            )
    ) {
        Box(
            modifier = Modifier
                .size(330.dp)
                .align(Alignment.Center)
                .offset(y = (-100).dp)
                .background(
                    Brush.radialGradient(
                        colors = listOf(Color(0x333A9CC8), Color(0x113A9CC8), Color.Transparent)
                    )
                )
        )

        Column(
            modifier = Modifier
                .fillMaxSize()
                .statusBarsPadding()
                .navigationBarsPadding()
        ) {
            Row(
                modifier = Modifier.fillMaxWidth().height(76.dp).padding(horizontal = 22.dp),
                verticalAlignment = Alignment.CenterVertically,
                horizontalArrangement = Arrangement.SpaceBetween
            ) {
                IconButton(onClick = { showMessage("ATLAS Menu") }) {
                    Icon(Icons.Default.Menu, contentDescription = "Menu", tint = Color.LightGray, modifier = Modifier.size(29.dp))
                }
                Row(verticalAlignment = Alignment.CenterVertically) {
                    Icon(Icons.Default.AllInclusive, contentDescription = "ATLAS Logo", tint = AtlasGold, modifier = Modifier.size(42.dp))
                    Spacer(Modifier.width(8.dp))
                    Text("ATLAS", color = AtlasGold, fontSize = 29.sp, fontWeight = FontWeight.ExtraBold, letterSpacing = 2.sp)
                }
                IconButton(onClick = { showMessage("Notifications") }) {
                    Icon(Icons.Default.NotificationsNone, contentDescription = "Notifications", tint = Color.LightGray, modifier = Modifier.size(27.dp))
                }
            }

            Row(
                modifier = Modifier.fillMaxWidth().padding(horizontal = 22.dp, vertical = 12.dp),
                verticalAlignment = Alignment.CenterVertically
            ) {
                Box(
                    modifier = Modifier.size(86.dp)
                        .border(2.dp, Brush.linearGradient(listOf(AtlasGold, Color.White, AtlasGold)), CircleShape)
                        .padding(4.dp).background(Color(0xFF243B52), CircleShape),
                    contentAlignment = Alignment.Center
                ) {
                    Icon(Icons.Default.Person, contentDescription = "Profile", tint = Color.White, modifier = Modifier.size(55.dp))
                }
                Spacer(Modifier.width(15.dp))
                Column(modifier = Modifier.weight(1f)) {
                    Text("Welcome back,", color = AtlasGold, fontSize = 17.sp)
                    Text(userName, color = Color.White, fontSize = 20.sp, fontWeight = FontWeight.Bold)
                    Text("Explore. Learn. Achieve.", color = AtlasGold.copy(alpha = 0.8f), fontSize = 14.sp)
                }
                Surface(
                    shape = RoundedCornerShape(30.dp), color = Color(0xFF443A2A),
                    modifier = Modifier.border(1.dp, AtlasGold.copy(alpha = 0.7f), RoundedCornerShape(30.dp))
                ) {
                    Row(modifier = Modifier.padding(horizontal = 12.dp, vertical = 8.dp), verticalAlignment = Alignment.CenterVertically) {
                        Icon(Icons.Default.EmojiEvents, contentDescription = "Pro", tint = AtlasGold, modifier = Modifier.size(17.dp))
                        Spacer(Modifier.width(5.dp))
                        Text("PRO", color = AtlasGold, fontWeight = FontWeight.Bold, fontSize = 13.sp)
                    }
                }
            }

            Spacer(Modifier.height(15.dp))

            Row(
                modifier = Modifier.fillMaxWidth().padding(horizontal = 22.dp).height(59.dp)
                    .shadow(12.dp, RoundedCornerShape(35.dp), ambientColor = AtlasCyan.copy(alpha = 0.2f))
                    .background(Color(0xFF263746).copy(alpha = 0.85f), RoundedCornerShape(35.dp))
                    .border(1.dp, Brush.linearGradient(listOf(AtlasGold.copy(alpha = 0.8f), AtlasCyan.copy(alpha = 0.7f), Color.White.copy(alpha = 0.3f))), RoundedCornerShape(35.dp))
                    .padding(horizontal = 17.dp),
                verticalAlignment = Alignment.CenterVertically
            ) {
                Icon(Icons.Default.Search, contentDescription = "Search", tint = AtlasMuted, modifier = Modifier.size(25.dp))
                Spacer(Modifier.width(12.dp))
                BasicTextField(
                    value = searchText, onValueChange = { searchText = it }, singleLine = true, modifier = Modifier.weight(1f),
                    textStyle = androidx.compose.ui.text.TextStyle(color = Color.White, fontSize = 15.sp),
                    decorationBox = { innerTextField ->
                        Box {
                            if (searchText.isEmpty()) Text("Search ATLAS and the universe of knowledge...", color = AtlasMuted, fontSize = 14.sp)
                            innerTextField()
                        }
                    }
                )
                IconButton(onClick = { showMessage("Voice search") }, modifier = Modifier.size(35.dp)) {
                    Icon(Icons.Default.MicNone, contentDescription = "Voice Search", tint = AtlasMuted, modifier = Modifier.size(24.dp))
                }
            }

            Spacer(Modifier.height(23.dp))

            LazyVerticalGrid(
                columns = GridCells.Fixed(3),
                modifier = Modifier.weight(1f).fillMaxWidth(),
                contentPadding = PaddingValues(horizontal = 20.dp, vertical = 5.dp),
                horizontalArrangement = Arrangement.spacedBy(12.dp),
                verticalArrangement = Arrangement.spacedBy(15.dp)
            ) {
                items(atlasFeatures) { feature ->
                    AtlasFeatureCard(feature = feature, onClick = { onFeatureClick(feature.title) })
                }
            }

            Row(
                modifier = Modifier.fillMaxWidth().padding(horizontal = 20.dp, vertical = 10.dp).height(75.dp)
                    .shadow(10.dp, RoundedCornerShape(19.dp), ambientColor = AtlasCyan.copy(alpha = 0.2f))
                    .background(Color(0xFF263746).copy(alpha = 0.85f), RoundedCornerShape(19.dp))
                    .border(1.dp, Color(0xFF4D827C).copy(alpha = 0.7f), RoundedCornerShape(19.dp))
                    .padding(horizontal = 18.dp),
                verticalAlignment = Alignment.CenterVertically
            ) {
                Box(modifier = Modifier.size(40.dp).background(Color(0xFF20C77A), CircleShape), contentAlignment = Alignment.Center) {
                    Icon(Icons.Default.Check, contentDescription = "Operational", tint = Color.White, modifier = Modifier.size(27.dp))
                }
                Spacer(Modifier.width(15.dp))
                Column {
                    Text("ATLAS Intelligence Status", color = Color.White, fontSize = 16.sp, fontWeight = FontWeight.SemiBold)
                    Text("All Systems Operational", color = Color(0xFF55D99A), fontSize = 15.sp)
                }
            }

            AtlasBottomNavigation(
                selected = selectedNavigation,
                onSelect = { selectedNavigation = it; onNavigationClick(it) }
            )
        }
    }
}

@Composable
fun AtlasFeatureCard(feature: AtlasFeature, onClick: () -> Unit) {
    val shape = RoundedCornerShape(19.dp)
    Column(
        modifier = Modifier.fillMaxWidth().height(151.dp)
            .shadow(12.dp, shape, ambientColor = feature.color.copy(alpha = 0.2f), spotColor = feature.color.copy(alpha = 0.25f))
            .background(Brush.linearGradient(colors = listOf(feature.color.copy(alpha = 0.16f), Color(0xFF192C3D).copy(alpha = 0.94f), Color(0xFF152332).copy(alpha = 0.95f))), shape)
            .border(1.4.dp, Brush.linearGradient(colors = listOf(feature.color.copy(alpha = 0.9f), Color.White.copy(alpha = 0.15f), feature.color.copy(alpha = 0.45f))), shape)
            .clickable { onClick() }
            .padding(horizontal = 5.dp, vertical = 12.dp),
        horizontalAlignment = Alignment.CenterHorizontally,
        verticalArrangement = Arrangement.Center
    ) {
        Icon(feature.icon, contentDescription = feature.title, tint = feature.color, modifier = Modifier.size(49.dp).shadow(7.dp, CircleShape, ambientColor = feature.color.copy(alpha = 0.4f)))
        Spacer(Modifier.height(11.dp))
        Text(feature.title, color = Color.White, fontSize = 12.sp, fontWeight = FontWeight.SemiBold, textAlign = TextAlign.Center, maxLines = 2, lineHeight = 15.sp)
        if (feature.subtitle.isNotEmpty()) {
            Spacer(Modifier.height(3.dp))
            Text(feature.subtitle, color = Color.LightGray.copy(alpha = 0.8f), fontSize = 10.sp, textAlign = TextAlign.Center)
        }
    }
}

@Composable
fun AtlasBottomNavigation(selected: String, onSelect: (String) -> Unit) {
    val items = listOf(
        Triple("Home", Icons.Default.Home, "Home"),
        Triple("Library", Icons.Default.Book, "Library"),
        Triple("AI Agents", Icons.Default.Psychology, "AI Agents"),
        Triple("Tools", Icons.Default.WorkspacePremium, "Tools"),
        Triple("Profile", Icons.Default.PersonOutline, "Profile")
    )
    Row(
        modifier = Modifier.fillMaxWidth().padding(horizontal = 20.dp, vertical = 8.dp).height(77.dp)
            .shadow(15.dp, RoundedCornerShape(24.dp), ambientColor = AtlasCyan.copy(alpha = 0.15f))
            .background(Color(0xFF202D3B).copy(alpha = 0.96f), RoundedCornerShape(24.dp))
            .border(1.dp, Color.White.copy(alpha = 0.15f), RoundedCornerShape(24.dp)),
        horizontalArrangement = Arrangement.SpaceEvenly,
        verticalAlignment = Alignment.CenterVertically
    ) {
        items.forEach { item ->
            val isSelected = selected == item.first
            Column(
                modifier = Modifier.weight(1f).fillMaxHeight().clickable { onSelect(item.first) },
                horizontalAlignment = Alignment.CenterHorizontally,
                verticalArrangement = Arrangement.Center
            ) {
                Box(
                    modifier = if (item.first == "AI Agents") {
                        Modifier.size(59.dp).shadow(12.dp, CircleShape, ambientColor = AtlasGold.copy(alpha = 0.5f))
                            .background(Brush.verticalGradient(listOf(Color(0xFF584A31), Color(0xFF1C2938))), CircleShape)
                            .border(1.5.dp, AtlasGold, CircleShape)
                    } else { Modifier.size(37.dp) },
                    contentAlignment = Alignment.Center
                ) {
                    Icon(item.second, contentDescription = item.first, tint = if (isSelected || item.first == "AI Agents") AtlasGold else Color(0xFF9CA8B7), modifier = Modifier.size(if (item.first == "AI Agents") 37.dp else 25.dp))
                }
                Spacer(Modifier.height(3.dp))
                Text(item.first, color = if (isSelected) AtlasGold else AtlasMuted, fontSize = 10.sp, fontWeight = if (isSelected) FontWeight.Bold else FontWeight.Normal, maxLines = 1)
            }
        }
    }
}
