import os
from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors

def create_pdf():
    # Automatically paths straight to your computer's Desktop folder
    desktop_path = os.path.join(os.path.expanduser("~"), "Desktop")
    pdf_filename = os.path.join(desktop_path, "Color_Theory_Master_Lecture_Sheet.pdf")
    
    doc = SimpleDocTemplate(
        pdf_filename, 
        pagesize=letter, 
        rightMargin=50, 
        leftMargin=50, 
        topMargin=50, 
        bottomMargin=50
    )
    
    styles = getSampleStyleSheet()
    title_style = ParagraphStyle('DocTitle', parent=styles['Heading1'], fontSize=21, textColor=colors.HexColor("#1A365D"), alignment=1, spaceAfter=4)
    subtitle_style = ParagraphStyle('DocSub', parent=styles['Normal'], fontSize=11, textColor=colors.HexColor("#4A5568"), alignment=1, spaceAfter=20)
    h1_style = ParagraphStyle('H1', parent=styles['Heading2'], fontSize=14, textColor=colors.HexColor("#2B6CB0"), spaceBefore=14, spaceAfter=8)
    h2_style = ParagraphStyle('H2', parent=styles['Heading3'], fontSize=11, textColor=colors.HexColor("#2D3748"), spaceBefore=8, spaceAfter=4)
    body_style = ParagraphStyle('Body', parent=styles['Normal'], fontSize=10, textColor=colors.HexColor("#2D3748"), leading=14, spaceAfter=6)
    bullet_style = ParagraphStyle('Bullet', parent=styles['Normal'], fontSize=10, textColor=colors.HexColor("#2D3748"), leading=14, leftIndent=15, spaceAfter=4)
    
    story = []
    
    # --- PAGE 1 ---
    story.append(Paragraph("🎨 MASTERING THE LANGUAGE OF COLOR", title_style))
    story.append(Paragraph("<b>Art Theory Comprehensive Lecture Sheet | Classes 4–6</b>", subtitle_style))
    
    story.append(Paragraph("1. The Anatomy of the Color Wheel", h1_style))
    story.append(Paragraph("The color wheel is not just a pretty circle; it is a scientific map showing exactly how every single color in the universe interacts with its neighbors. Think of it as the family tree of visual language.", body_style))
    
    story.append(Paragraph("A. The Royal Foundations (Primary Colors)", h2_style))
    story.append(Paragraph("• <b>The Lineup:</b> Red, Yellow, and Blue.", bullet_style))
    story.append(Paragraph("• <b>The Golden Rule:</b> These are the independent 'parent' colors. You <b>cannot</b> create them by mixing any other colors together on Earth. Every other hue is born from these three.", bullet_style))
    
    story.append(Paragraph("B. The First Generation Mix (Secondary Colors)", h2_style))
    story.append(Paragraph("• <b>The Lineup:</b> Orange, Green, and Purple.", bullet_style))
    story.append(Paragraph("• <b>The Recipe:</b> Created by combining exactly equal parts of two Primary colors.", bullet_style))
    story.append(Paragraph("  - Red + Yellow = <b>Orange</b>", bullet_style))
    story.append(Paragraph("  - Yellow + Blue = <b>Green</b>", bullet_style))
    story.append(Paragraph("  - Blue + Red = <b>Purple</b>", bullet_style))
    
    story.append(Paragraph("C. The In-Betweeners (Tertiary Colors)", h2_style))
    story.append(Paragraph("• <b>The Concept:</b> These are born when you mix a Primary color with a neighboring Secondary color.", bullet_style))
    story.append(Paragraph("• <b>The Naming Cheat Code:</b> They always carry a hyphenated name, and the <i>Primary color always gets listed first</i> (e.g., Yellow-Green, Red-Orange, Blue-Green, Blue-Purple).", bullet_style))
    
    story.append(PageBreak())
    
    # --- PAGE 2 ---
    story.append(Paragraph("2. Color Temperature (The Mood Creators)", h1_style))
    story.append(Paragraph("Splitting the color wheel straight down the middle divides it into two psychological zones that can trick your brain into feeling physical warmth or a freezing chill.", body_style))
    
    story.append(Paragraph("🔥 Warm Colors (The Attention Grabbers)", h2_style))
    story.append(Paragraph("• <b>The Members:</b> Red, Orange, and Yellow.", bullet_style))
    story.append(Paragraph("• <b>The Brain Connection:</b> Think of a blazing summer afternoon sun (<i>Boishakh</i>), glowing fire embers, or dry bricks. These colors bring intense energy, excitement, speed, and even trigger hunger.", bullet_style))
    story.append(Paragraph("• <b>The Visual Trick:</b> Warm colors physically <b>advance</b> (pop forward) directly toward the viewer's eyes in any composition.", bullet_style))
    
    story.append(Paragraph("❄️ Cool Colors (The Peace Makers)", h2_style))
    story.append(Paragraph("• <b>The Members:</b> Blue, Green, and Purple.", bullet_style))
    story.append(Paragraph("• <b>The Brain Connection:</b> Think of deep monsoon river currents, the dark shadow under an ancient Banyan tree, or fresh winter fog. These colors evoke feelings of calm, safety, distance, and deep mystery.", bullet_style))
    story.append(Paragraph("• <b>The Visual Trick:</b> Cool colors <b>recede</b> (sink away into the background), giving your artwork a sense of massive space and depth.", bullet_style))
    
    story.append(Paragraph("3. Complementary Colors (The Visual Rivals)", h1_style))
    story.append(Paragraph("Complementary colors are absolute opposites that sit directly across from one another on the color wheel map.", body_style))
    story.append(Paragraph("• <b>The Core Heavyweight Matchups:</b><br/>  - <b>Red</b> vs. <b>Green</b><br/>  - <b>Blue</b> vs. <b>Orange</b><br/>  - <b>Yellow</b> vs. <b>Purple</b>", bullet_style))
    story.append(Paragraph("• <b>The Paradox Rule:</b> When placed completely <i>side-by-side</i>, they create an extreme visual clash that makes both look hyper-vibrant and electric. However, if you dare to <i>mix them together on your brush</i>, they instantly destroy one another, canceling out all intensity to form a dull, muddy brown-grey.", bullet_style))
    story.append(Paragraph("• <b>The Designer's Trick:</b> Want a yellow bird to leap off the page? Paint a purple background!", bullet_style))
    
    story.append(PageBreak())
    
    # --- PAGE 3 ---
    story.append(Paragraph("4. Mind-Blowing Color Facts & Pro-Cheat Codes", h1_style))
    story.append(Paragraph("• <b>The Fast-Food Appetite Trap:</b> Major global fast-food brands use red and yellow because red triggers urgency and yellow sparks happiness, commanding your brain to feel hungry!", bullet_style))
    story.append(Paragraph("• <b>The Multi-Million Dollar Blue:</b> During the Renaissance, Ultramarine blue paint was made from crushed raw lapis lazuli gemstones. It was more valuable than solid gold!", bullet_style))
    story.append(Paragraph("• <b>The Shadow Illusion:</b> Never use pure black out of a tube to paint shadows. Use a deeply saturated Cool Color like dark indigo or deep purple instead.", bullet_style))
    
    story.append(Paragraph("5. Practical Lab Exercises (To Be Done in Class)", h1_style))
    story.append(Paragraph("<b>🏋️ Exercise 1: The Stripped-Down Palette Challenge</b>", h2_style))
    story.append(Paragraph("Using only primary Red, Yellow, Blue, along with basic black and white, paint a landscape of a rural Bangladeshi riverbank. You must mix your own custom greens and browns.", bullet_style))
    story.append(Spacer(1, 4))
    story.append(Paragraph("<b>🏋️ Exercise 2: The Stare-Down Phantom Test</b>", h2_style))
    story.append(Paragraph("Stare into a bright solid Green square for 45 seconds. Then, quickly look at a white wall to watch your eyes project a floating, glowing phantom square of Red.", bullet_style))
    story.append(Spacer(1, 4))
    story.append(Paragraph("<b>🏋️ Exercise 3: The Split-Climate Tree</b>", h2_style))
    story.append(Paragraph("Sketch a single tree spanning across a folded page. Color the left side background using exclusively Warm Colors and the right side using strictly Cool Colors.", bullet_style))
    
    doc.build(story)
    print("\n" + "="*50)
    print("🎉 SUCCESS! THE SCRIPT EXECUTED PERFECTLY!")
    print(f"📍 OUTPUT LOCATION: {pdf_filename}")
    print("="*50 + "\n")

if __name__ == '__main__':
    create_pdf()
