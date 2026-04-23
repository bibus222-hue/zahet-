import androidx.compose.foundation.Canvas
import androidx.compose.foundation.layout.*
import androidx.compose.material3.*
import androidx.compose.runtime.*
import androidx.compose.ui.Modifier
import androidx.compose.ui.geometry.Offset
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.drawscope.Stroke
import androidx.compose.ui.unit.dp

@Composable
fun ScaleScene() {
    var progress by remember { mutableStateOf(0f) } // 0..1 (0%..100%)

    Column(
        modifier = Modifier.fillMaxSize().padding(32.dp),
        verticalArrangement = Arrangement.Center
    ) {
        Text(
            text = "Шкала: ${(progress * 100).toInt()}%",
            style = MaterialTheme.typography.headlineMedium
        )

        Spacer(modifier = Modifier.height(20.dp))

        // 2D сцена с прогресс-баром на основе изображения (Canvas)
        Canvas(
            modifier = Modifier
                .fillMaxWidth()
                .height(50.dp)
        ) {
            // Фон шкалы (серая полоса)
            drawRect(
                color = Color.Gray,
                topLeft = Offset.Zero,
                size = size
            )

            // Заполненная часть (зелёная пропорционально progress)
            drawRect(
                color = Color.Green,
                topLeft = Offset.Zero,
                size = size.copy(width = size.width * progress)
            )

            // Рамка
            drawRect(
                color = Color.Black,
                topLeft = Offset.Zero,
                size = size,
                style = Stroke(width = 2f)
            )
        }

        Spacer(modifier = Modifier.height(20.dp))

        // Кнопка для увеличения шкалы
        Button(
            onClick = {
                progress = (progress + 0.1f).coerceAtMost(1f)
            },
            modifier = Modifier.fillMaxWidth()
        ) {
            Text("+10%")
        }
    }
}

// Точка входа (main функция)
fun main() = application {
    MaterialTheme {
        ScaleScene()
    }
}