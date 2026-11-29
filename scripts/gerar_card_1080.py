import os
from PIL import Image, ImageDraw, ImageFont

def create_card():
    W, H = 1080, 1080
    img = Image.new("RGBA", (W, H), (248, 250, 252, 255))
    draw = ImageDraw.Draw(img)

    # 1. Subtle Background Elements & Border Frame
    # Outer luxury border
    draw.rounded_rectangle([20, 20, W - 20, H - 20], radius=32, outline=(226, 232, 240, 255), width=2)
    
    # Top background glow simulation
    for r in range(400, 0, -20):
        alpha = int(12 * (1 - r / 400))
        draw.ellipse([W//2 - r, -r + 100, W//2 + r, r + 100], fill=(255, 107, 0, alpha))

    # Fonts
    font_path_black = "C:/Windows/Fonts/seguibl.ttf"
    font_path_bold = "C:/Windows/Fonts/segoeuib.ttf"
    font_path_semi = "C:/Windows/Fonts/segoeui.ttf"

    font_badge = ImageFont.truetype(font_path_black, 19)
    font_title = ImageFont.truetype(font_path_black, 52)
    font_subtitle = ImageFont.truetype(font_path_bold, 28)
    font_desc = ImageFont.truetype(font_path_semi, 20)
    font_card_title = ImageFont.truetype(font_path_bold, 22)
    font_card_desc = ImageFont.truetype(font_path_semi, 16)
    font_cta_btn = ImageFont.truetype(font_path_bold, 26)
    font_footer_sub = ImageFont.truetype(font_path_semi, 17)

    # 2. Header: Logo Educamob + Badge
    logo_path = "apps/recuperacao/assets/logo-educamob.png"
    if os.path.exists(logo_path):
        logo = Image.open(logo_path).convert("RGBA")
        target_h = 56
        target_w = int(logo.width * (target_h / logo.height))
        logo = logo.resize((target_w, target_h), Image.Resampling.LANCZOS)
        img.paste(logo, (60, 58), logo)
    else:
        draw.text((60, 60), "Educamob", font=font_title, fill=(255, 107, 0))

    # Badge "OPERAÇÃO APROVAÇÃO 2026"
    badge_text = "OPERAÇÃO APROVAÇÃO 2026"
    bbox = font_badge.getbbox(badge_text)
    bw = bbox[2] - bbox[0] + 46
    bh = 42
    bx = W - 60 - bw
    by = 64

    # Badge gradient background
    badge_img = Image.new("RGBA", (bw, bh), (0, 0, 0, 0))
    bdraw = ImageDraw.Draw(badge_img)
    for x in range(bw):
        ratio = x / bw
        r = int(255 * (1 - ratio) + 230 * ratio)
        g = int(107 * (1 - ratio) + 81 * ratio)
        b = int(0)
        bdraw.line([(x, 0), (x, bh)], fill=(r, g, b, 255))
    
    # Mask rounded badge
    mask = Image.new("L", (bw, bh), 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, bw, bh], radius=bh//2, fill=255)
    img.paste(badge_img, (bx, by), mask)

    # Pulse dot inside badge
    draw.ellipse([bx + 16, by + bh//2 - 4, bx + 24, by + bh//2 + 4], fill=(255, 255, 255, 255))
    draw.text((bx + 32, by + 10), badge_text, font=font_badge, fill=(255, 255, 255))

    # 3. Main Headlines
    ty = 165
    draw.text((60, ty), "Seu filho(a) aprovado", font=font_title, fill=(15, 23, 42))
    ty += 64
    draw.text((60, ty), "na Recuperação.", font=font_title, fill=(255, 107, 0))
    ty += 68
    draw.text((60, ty), "A tranquilidade da sua família de volta.", font=font_subtitle, fill=(234, 88, 12))
    ty += 42
    draw.text((60, ty), "Método estruturado para recuperar as notas em Salvador, com acolhimento e foco no resultado.", font=font_desc, fill=(71, 85, 105))

    # 4. Grid of 4 Core Pillars
    grid_y = 390
    card_w = 460
    card_h = 160
    col1_x = 60
    col2_x = 560
    row1_y = grid_y
    row2_y = grid_y + card_h + 20

    pillars = [
        {"icon": "Raio-X", "tag": "DIAGNÓSTICO", "title": "Raio-X no Boletim", "desc": "Mapeamento rigoroso das defasagens na 1ª aula para montar um plano cirúrgico.", "pos": (col1_x, row1_y)},
        {"icon": "Aulas", "tag": "CARGA HORÁRIA", "title": "Aulas Semanais por Matéria", "desc": "Carga horária estruturada dedicada a cada disciplina, sem sobrecarga.", "pos": (col2_x, row1_y)},
        {"icon": "Híbrido", "tag": "COMPLETUDE", "title": "Presencial + Mob.me", "desc": "Aulas em nossa sala na Pituba somadas à IA educacional para estudar em casa 24h.", "pos": (col1_x, row2_y)},
        {"icon": "100%", "tag": "COMPROVADO", "title": "100% de Aprovados", "desc": "Mais de 500 aprovações registradas nos últimos 5 anos nas escolas de Salvador.", "pos": (col2_x, row2_y)},
    ]

    for p in pillars:
        x, y = p["pos"]
        # Card background
        draw.rounded_rectangle([x, y, x + card_w, y + card_h], radius=16, fill=(255, 255, 255, 255), outline=(226, 232, 240, 255), width=1)
        # Left accent stripe
        draw.rounded_rectangle([x, y + 15, x + 5, y + card_h - 15], radius=3, fill=(255, 107, 0, 255))
        
        # Tag pill
        tag_w = len(p["tag"]) * 9 + 16
        draw.rounded_rectangle([x + 22, y + 18, x + 22 + tag_w, y + 38], radius=6, fill=(255, 247, 237, 255))
        draw.text((x + 30, y + 21), p["tag"], font=ImageFont.truetype(font_path_bold, 11), fill=(194, 65, 12))
        
        # Title
        draw.text((x + 22, y + 46), p["title"], font=font_card_title, fill=(15, 23, 42))
        
        # Desc (multiline)
        desc_lines = []
        words = p["desc"].split()
        curr = ""
        for w in words:
            test = curr + " " + w if curr else w
            if len(test) > 42:
                desc_lines.append(curr)
                curr = w
            else:
                curr = test
        if curr:
            desc_lines.append(curr)
        
        dy = y + 84
        for l in desc_lines[:3]:
            draw.text((x + 22, dy), l, font=font_card_desc, fill=(71, 85, 105))
            dy += 22

    # 5. Manifesto / Frase de Impacto
    man_y = 755
    man_w = W - 120
    man_h = 100
    draw.rounded_rectangle([60, man_y, 60 + man_w, man_y + man_h], radius=16, fill=(255, 247, 237, 255), outline=(254, 215, 170, 255), width=1)
    quote_font = ImageFont.truetype(font_path_black, 22)
    quote_sub = ImageFont.truetype(font_path_semi, 16)
    draw.text((90, man_y + 20), '"Escute com carinho. Você NÃO falhou."', font=quote_font, fill=(194, 65, 12))
    draw.text((90, man_y + 54), "A Recuperação escolar não é castigo: é a oportunidade de sanar lacunas com o método correto.", font=quote_sub, fill=(71, 85, 105))

    # 6. Bottom CTA & Contact Banner
    cta_y = 880
    cta_w = W - 120
    cta_h = 95
    # Green WhatsApp banner
    cta_img = Image.new("RGBA", (cta_w, cta_h), (0, 0, 0, 0))
    cdraw = ImageDraw.Draw(cta_img)
    for x in range(cta_w):
        ratio = x / cta_w
        r = int(22 * (1 - ratio) + 21 * ratio)
        g = int(163 * (1 - ratio) + 128 * ratio)
        b = int(74 * (1 - ratio) + 61 * ratio)
        cdraw.line([(x, 0), (x, cta_h)], fill=(r, g, b, 255))
    
    cmask = Image.new("L", (cta_w, cta_h), 0)
    ImageDraw.Draw(cmask).rounded_rectangle([0, 0, cta_w, cta_h], radius=20, fill=255)
    img.paste(cta_img, (60, cta_y), cmask)

    # Text in CTA
    cta_title = "Falar com a Coordenação no WhatsApp"
    cta_phone = "(71) 98838-1139"
    full_cta = f"{cta_title}  •  {cta_phone}"
    draw.text((100, cta_y + 18), "PLANTÃO DE RECUPERAÇÃO 2026", font=ImageFont.truetype(font_path_bold, 13), fill=(187, 247, 208))
    draw.text((100, cta_y + 40), full_cta, font=font_cta_btn, fill=(255, 255, 255))

    # 7. Bottom Footnote
    foot_y = 1000
    draw.text((60, foot_y), "Shopping Ateliê Place, Pituba, Salvador - BA  •  Vagas Limitadas por Turma", font=font_footer_sub, fill=(100, 116, 139))
    draw.text((W - 370, foot_y), "recuperacao.educamob.com.br", font=ImageFont.truetype(font_path_bold, 17), fill=(255, 107, 0))

    # Save to assets
    out_path = "apps/recuperacao/assets/card-operacao-aprovacao-1080x1080.png"
    img.save(out_path, "PNG", quality=95)
    print("Card saved to:", out_path)

if __name__ == "__main__":
    create_card()
