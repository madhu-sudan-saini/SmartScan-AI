package com.smartscanai.app

import android.content.Intent
import android.os.Bundle
import android.view.View
import android.view.animation.AccelerateDecelerateInterpolator
import androidx.appcompat.app.AppCompatActivity
import com.smartscanai.app.databinding.ActivityMainBinding

class MainActivity : AppCompatActivity() {

    private lateinit var binding: ActivityMainBinding

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        binding = ActivityMainBinding.inflate(layoutInflater)
        setContentView(binding.root)

        window.statusBarColor = android.graphics.Color.TRANSPARENT
        window.decorView.systemUiVisibility = View.SYSTEM_UI_FLAG_LAYOUT_FULLSCREEN

        startEntryAnimation()
        startFloatingAnimation()

        binding.btnScan.setOnClickListener {
            startActivity(Intent(this, CameraActivity::class.java))
            overridePendingTransition(android.R.anim.fade_in, android.R.anim.fade_out)
        }
    }

    private fun startEntryAnimation() {
        binding.contentLayout.alpha = 0f
        binding.contentLayout.translationY = 60f
        binding.contentLayout.animate()
            .alpha(1f)
            .translationY(0f)
            .setDuration(800)
            .setInterpolator(AccelerateDecelerateInterpolator())
            .start()
    }

    private fun startFloatingAnimation() {
        binding.tvEmoji.animate()
            .translationY(-20f)
            .setDuration(1800)
            .setInterpolator(AccelerateDecelerateInterpolator())
            .withEndAction {
                binding.tvEmoji.animate()
                    .translationY(0f)
                    .setDuration(1800)
                    .setInterpolator(AccelerateDecelerateInterpolator())
                    .withEndAction { startFloatingAnimation() }
                    .start()
            }
            .start()
    }
}
