# 🌊 Brighten a Dark Ocean Image using Gamma Correction

## 📘 Project Description
This project enhances the brightness and visibility of a **dark ocean image** using **gamma correction**.  
Gamma correction is a nonlinear operation that adjusts image luminance to make dark regions more visible without overexposing bright areas.

---

## 🎯 Objective
To **brighten a dark ocean image** using gamma correction with **Python and OpenCV**, improving visibility and details in low-light underwater scenes.

---

## ⚙️ How It Works
1. The input ocean image is loaded using OpenCV.  
2. Gamma correction is applied using the formula:

   \[
   \text{Output Pixel} = 255 \times \left(\frac{\text{Input Pixel}}{255}\right)^\gamma
   \]

3. Choosing **γ < 1** (for example, 0.5) brightens the image.  
4. The processed image is displayed and saved.

---

## 🧠 What is Gamma Correction?
Gamma correction adjusts brightness according to human perception of light.  
- **γ < 1** → Brightens dark images  
- **γ > 1** → Darkens bright images  

This method is widely used in photography, graphics, and vision enhancement.


---

## 🚀 Steps to Run

### 1️⃣ Install dependencies
```bash
pip install -r requirements.txt

