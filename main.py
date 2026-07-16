import os
from datetime import datetime

def read_company_info(filepath):
    company_data = {}
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            for line in f:

                line = line.strip()

                if ':' in line:

                    key, value = line.split(':', 1)
                    company_data[key.strip()] = value.strip()

    except FileNotFoundError:
        print(f"Ошибка: файл {filepath} не найден!")
        company_data = {
            'Полное наименование': 'Акционерное общество «Сеть Дата-Центров «Селектел»',
            'Сокращенное наименование': 'АО «Сеть Дата-Центров «Селектел» (бренд Selectel)',
            'Организационно-правовая форма': 'Акционерное общество',
            'Основные виды деятельности': 'Облачные сервисы (IaaS), выделенные серверы, услуги дата-центров',
            'Территориальное размещение': 'г. Санкт-Петербург, ул. Цветочная, д. 21',
            'Краткое описание': 'Selectel — ведущий российский провайдер IT-инфраструктуры.'
        }
    return company_data

#Читает список шрифтов из файла
def read_fonts(filepath):
    fonts = []
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            for line in f:
                line = line.strip()
                if line and '|' in line:
                    name, url = line.split('|', 1)
                    fonts.append({
                        'name': name.strip(),
                        'url': url.strip(),
                        'css_family': f"'{name.strip()}', sans-serif"
                    })
    except FileNotFoundError:

        print(f"Ошибка: файл {filepath} не найден!")
        fonts = [
            {'name': 'Manrope', 'url': 'https://fonts.googleapis.com/css2?family=Manrope:wght@200..800&display=swap', 'css_family': "'Manrope', sans-serif"},
            {'name': 'Roboto', 'url': 'https://fonts.googleapis.com/css2?family=Roboto:wght@300;400;700&display=swap', 'css_family': "'Roboto', sans-serif"},

            {'name': 'Montserrat', 'url': 'https://fonts.googleapis.com/css2?family=Montserrat:wght@300;400;700&display=swap', 'css_family': "'Montserrat', sans-serif"},
            {'name': 'Open Sans', 'url': 'https://fonts.googleapis.com/css2?family=Open+Sans:wght@300;400;700&display=swap', 'css_family': "'Open Sans', sans-serif"},
            {'name': 'Lato', 'url': 'https://fonts.googleapis.com/css2?family=Lato:wght@300;400;700&display=swap', 'css_family': "'Lato', sans-serif"},
            {'name': 'Inter', 'url': 'https://fonts.googleapis.com/css2?family=Inter:wght@300;400;700&display=swap', 'css_family': "'Inter', sans-serif"},
        ]
    return fonts

#Генерирует HTML-страницу в стиле Selectel
def generate_html(company_data, fonts, output_dir='output'):

    
    os.makedirs(output_dir, exist_ok=True)
    default_font = fonts[0] if fonts else {'name': 'Manrope', 'css_family': "'Manrope', sans-serif"}
    
    info_items = ''
    info_keys = ['Полное наименование', 'Сокращенное наименование', 
                 'Организационно-правовая форма', 'Основные виды деятельности', 
                 'Территориальное размещение', 'Краткое описание']
    
    for key in info_keys:
        if key in company_data:
            info_items += f'''
                <div class="info-card">
                    <div class="info-label">{key}</div>
                    <div class="info-value">{company_data[key]}</div>
                </div>
            '''
    
    font_links = ''
    for font in fonts:
        font_links += f'    <link href="{font["url"]}" rel="stylesheet">\n'

    
    font_options = ''
    for i, font in enumerate(fonts):
        selected = 'selected' if i == 0 else ''
        font_options += f'                <option value="{font["css_family"]}" data-name="{font["name"]}" {selected}>{font["name"]}</option>\n'
    
    preview_text = company_data.get('Краткое описание', 'Selectel — ведущий российский провайдер IT-инфраструктуры.')

    
    html_content = f'''<!DOCTYPE html>
<html lang="ru">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Selectel — Информация об организации</title>
    
{font_links}
    
    <style>
        * {{
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }}


        body {{

            background: #F8F9FA;
            font-family: {default_font['css_family']};
            color: #092433;
            min-height: 100vh;
            padding: 40px 20px;
        }}

        /* Header с логотипом и dropdown */
        .header {{
            max-width: 1200px;
            margin: 0 auto 40px;
            display: flex;
            align-items: center;
            justify-content: space-between;
            padding-bottom: 20px;
            border-bottom: 1px solid rgba(9, 36, 51, 0.08);
            flex-wrap: wrap;
            gap: 16px;
        }}

        .header-left {{
            display: flex;
            align-items: center;
            gap: 12px;
        }}

        .logo {{
            display: flex;
            align-items: center;
            gap: 12px;
            text-decoration: none;
        }}

        .logo svg {{
            height: 32px;
            width: auto;
        }}

        .logo-text {{
            font-size: 1.5rem;

            font-weight: 700;
            color: #092433;
            letter-spacing: -0.5px;
        }}

        .logo-text span {{
            color: #E83A50;
        }}

        .header-badge {{
            background: #092433;
            color: #FFFFFF;
            padding: 6px 16px;
            border-radius: 20px;
            font-size: 0.75rem;
            font-weight: 500;
            letter-spacing: 0.5px;
            white-space: nowrap;
        }}

        .font-selector {{

            display: flex;
            align-items: center;
            gap: 10px;
        }}

        .font-selector label {{
            font-size: 0.8rem;

            font-weight: 500;
            color: #6B7A83;
            letter-spacing: 0.3px;
        }}

        .font-selector select {{
            padding: 8px 32px 8px 14px;
            border: 2px solid #E8ECEF;
            border-radius: 8px;
            font-size: 0.9rem;
            font-weight: 500;
            color: #092433;
            background: #FFFFFF;
            cursor: pointer;
            appearance: none;

            background-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='12' height='8' viewBox='0 0 12 8'%3E%3Cpath d='M1 1l5 5 5-5' stroke='%236B7A83' stroke-width='1.5' fill='none' stroke-linecap='round' stroke-linejoin='round'/%3E%3C/svg%3E");

            background-repeat: no-repeat;
            background-position: right 12px center;
            transition: border-color 0.25s ease, box-shadow 0.25s ease;
            min-width: 140px;
        }}


        .font-selector select:hover {{
            border-color: #CBD5DC;
        }}

        .font-selector select:focus {{
            outline: none;
            border-color: #E83A50;
            box-shadow: 0 0 0 3px rgba(232, 58, 80, 0.12);
        }}

        .font-selector select option {{
            padding: 8px;
        }}


        .container {{
            max-width: 1200px;
            margin: 0 auto;
        }}

        .hero {{

            background: linear-gradient(135deg, #092433 0%, #0d3550 100%);
            border-radius: 24px;
            padding: 60px 50px;
            margin-bottom: 40px;
            color: #FFFFFF;
            position: relative;
            overflow: hidden;
        }}

        .hero::before {{

            content: '';
            position: absolute;
            top: -50%;
            right: -20%;
            width: 600px;
            height: 600px;
            background: rgba(232, 58, 80, 0.08);
            border-radius: 50%;
            pointer-events: none;
        }}

        .hero-content {{

            position: relative;
            z-index: 1;

        }}

        .hero h1 {{
            font-size: 2.8rem;
            font-weight: 700;
            margin-bottom: 16px;
            letter-spacing: -1px;
        }}


        .hero h1 .accent {{
            color: #E83A50;
        }}

        .hero p {{
            font-size: 1.1rem;
            opacity: 0.85;
            max-width: 600px;
            line-height: 1.7;
        }}


        .hero-stats {{
            display: flex;
            gap: 40px;
            margin-top: 30px;
        }}

        .hero-stat {{
            display: flex;
            flex-direction: column;
        }}

        .hero-stat .number {{
            font-size: 2rem;
            font-weight: 700;

            color: #E83A50;
        }}

        .hero-stat .label {{
            font-size: 0.85rem;
            opacity: 0.7;
        }}

        /* Секция с информацией */
        .section-title {{
            font-size: 1.8rem;
            font-weight: 700;
            margin-bottom: 24px;
            color: #092433;
            letter-spacing: -0.5px;
        }}


        .info-grid {{
            display: grid;

            grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
            gap: 16px;
            margin-bottom: 40px;
        }}

        .info-card {{
            background: #FFFFFF;
            border-radius: 12px;
            padding: 20px 24px;
            box-shadow: 0 1px 3px rgba(9, 36, 51, 0.06);
            border: 1px solid rgba(9, 36, 51, 0.06);
            transition: all 0.3s ease;
        }}


        .info-card:hover {{
            box-shadow: 0 4px 12px rgba(9, 36, 51, 0.1);
            transform: translateY(-2px);
        }}

        .info-card .info-label {{
            font-size: 0.7rem;
            font-weight: 600;
            text-transform: uppercase;
            letter-spacing: 0.8px;
            color: #6B7A83;
            margin-bottom: 6px;
        }}

        .info-card .info-value {{
            font-size: 1rem;
            font-weight: 500;
            color: #092433;

            line-height: 1.5;
        }}


        .footer {{
            max-width: 1200px;
            margin: 40px auto 0;
            padding: 24px 20px;
            text-align: center;
            font-size: 0.8rem;
            color: #6B7A83;
            border-top: 1px solid rgba(9, 36, 51, 0.06);
        }}


        .footer .highlight {{
            color: #E83A50;
        }}

        .footer-link {{
        color: #E83A50;
        text-decoration: none;
        font-weight: 500;
        transition: all 0.2s ease;
    }}

    .footer-link:hover {{
        text-decoration: underline;
        opacity: 0.8;
    }}

    .footer-link svg {{
        display: inline-block;
        vertical-align: middle;
        margin-right: 4px;
    }}

        @media (max-width: 768px) {{
            body {{
                padding: 20px 12px;
            }}
            
            .header {{
                flex-direction: column;
                align-items: flex-start;
            }}

            .header-left {{
                width: 100%;
                justify-content: space-between;

            }}

            .font-selector {{

                width: 100%;
            }}

            .font-selector select {{
                flex: 1;
                min-width: 0;

            }}

            .hero {{
                padding: 32px 24px;
            }}
            
            .hero h1 {{
                font-size: 2rem;
            }}
            
            .hero-stats {{
                flex-wrap: wrap;

                gap: 20px;
            }}
            
            .info-grid {{
                grid-template-columns: 1fr;
            }}
        }}

        @media (max-width: 480px) {{
            .hero h1 {{
                font-size: 1.6rem;
            }}

            .header-badge {{
                font-size: 0.65rem;
                padding: 4px 12px;
            }}

            .logo-text {{
                font-size: 1.2rem;
            }}
        }}

    </style>
</head>
<body>

    <header class="header">
        <div class="header-left">

            <a href="#" class="logo">
                <svg viewBox="0 0 141 28" fill="none" xmlns="http://www.w3.org/2000/svg">
                    <path d="M110.222 23.3085L110.473 27.4011C109.821 27.7505 108.063 27.9002 107.209 27.9002C102.791 27.9002 99.627 25.1551 99.5265 20.3139H104.197C104.397 22.3602 106.004 23.6079 107.912 23.6079C108.364 23.558 109.821 23.4083 110.222 23.3085ZM46.8508 27.6007H51.5208V1.79724H46.8508V27.6007ZM87.8766 11.2801C90.0861 11.2801 91.944 12.3782 92.7977 13.9753L96.7145 11.7792C95.208 8.78464 91.8436 6.83815 87.8766 6.83815C81.8006 6.83815 77.1808 11.4299 77.1808 17.469C77.1808 23.5081 81.8508 28 87.9268 28C91.693 28 94.9067 26.3031 96.7145 23.6079L92.7977 21.2122C91.7934 22.6596 89.9857 23.558 87.9268 23.558C84.4118 23.558 81.8006 20.9128 81.8006 17.4191C81.8006 13.9254 84.3615 11.2801 87.8766 11.2801ZM44.1894 16.5207C44.1894 11.0805 39.8709 6.83815 34.3472 6.83815C28.4218 6.83815 23.802 11.4299 23.802 17.3193C23.802 23.4083 28.5222 28 34.4476 28C38.6657 28 42.1306 26.353 43.637 23.6079L39.9211 21.2122C38.967 22.8094 36.858 23.8076 34.5481 23.8076C31.2339 23.8076 28.9742 21.8112 28.472 18.5171H44.0387C44.1392 17.8683 44.1894 17.0697 44.1894 16.5207ZM28.6227 14.9735C29.3257 12.3283 31.2841 10.6313 34.0961 10.6313C36.9082 10.6313 39.0172 12.4281 39.2683 14.9735H28.6227ZM74.5696 16.5207C74.5696 11.0805 70.2511 6.83815 64.7274 6.83815C58.802 6.83815 54.1822 11.4299 54.1822 17.3193C54.1822 23.4083 58.9024 28 64.8278 28C69.0459 28 72.5108 26.353 74.0172 23.6079L70.3013 21.2122C69.3472 22.8094 67.2382 23.8076 64.9283 23.8076C61.6141 23.8076 59.3544 21.8112 58.8522 18.5171H74.4189C74.5194 17.8683 74.5696 17.0697 74.5696 16.5207ZM58.9527 14.9735C59.6557 12.3283 61.6141 10.6313 64.4261 10.6313C67.2382 10.6313 69.3472 12.4281 69.5983 14.9735H58.9527ZM132.669 16.5207C132.669 11.0805 128.35 6.83815 122.826 6.83815C116.901 6.83815 112.281 11.4299 112.281 17.3193C112.281 23.4083 117.001 28 122.927 28C127.145 28 130.61 26.3031 132.116 23.6079L128.4 21.2122C127.446 22.6596 125.337 23.558 123.027 23.558C119.713 23.558 117.453 21.8112 116.951 18.5171H132.518C132.618 17.8683 132.669 17.0697 132.669 16.5207ZM117.102 14.9735C117.805 12.3283 119.763 10.6313 122.575 10.6313C125.387 10.6313 127.496 12.4281 127.747 14.9735H117.102ZM135.33 27.6007H140V1.79724H135.33V27.6007ZM15.4663 22.8094C14.3615 23.5081 13.0057 23.8575 11.4491 23.8575C9.79197 23.8575 8.33572 23.4083 7.08034 22.5099C5.82496 21.6115 5.02152 20.4137 4.6198 18.8166L0 19.5153C0.251076 21.2122 0.903874 22.7095 1.90818 24.0072C2.91248 25.3049 4.21808 26.2532 5.82496 26.9519C7.43185 27.6506 9.18938 28 11.1478 28C13.056 28 14.8135 27.7005 16.4204 27.0517C18.0273 26.4029 19.2826 25.4546 20.2869 24.2068C21.1406 23.1088 21.5925 21.8112 21.693 20.3139H17.0732C16.9727 21.3121 16.4706 22.1605 15.4663 22.8094Z" fill="#092433"/>

                    <path d="M104.147 18.5166H99.4765V11.629V7.23695V1.79676H104.147V7.23695H110.273V11.629H104.147V18.5166ZM20.5884 15.6717C19.8352 14.6735 18.9313 13.9748 17.927 13.4757C16.9227 13.0265 15.7677 12.6272 14.5124 12.2779L9.6917 10.8804C8.48654 10.5809 7.53245 10.1816 6.77922 9.73245C6.07621 9.28326 5.67449 8.58452 5.67449 7.63623C5.67449 6.93749 5.92556 6.33857 6.3775 5.78956C6.82944 5.24055 7.48224 4.84127 8.28568 4.54181C9.08912 4.24235 9.94278 4.14253 10.7964 4.14253C12.2527 4.19244 13.5081 4.59172 14.6128 5.39028C15.7175 6.18884 16.4205 7.28686 16.7218 8.63443L21.4923 7.83587C21.0906 6.18884 20.3875 4.74145 19.4335 3.59352C18.4794 2.44559 17.2742 1.54721 15.7677 0.94829C14.3115 0.34937 12.6544 0 10.8467 0C9.03891 0.04991 7.38181 0.29946 5.87535 0.94829C4.36889 1.54721 3.21394 2.44559 2.36028 3.64343C1.50662 4.79136 1.05469 6.23875 1.05469 7.88578C1.05469 9.93209 1.60706 11.4793 2.76201 12.4775C3.91695 13.4757 5.32298 14.2244 7.0303 14.6735L14.0604 16.7698C15.1149 17.0692 15.8682 17.5184 16.3703 18.0175C16.521 18.1672 16.6214 18.317 16.7218 18.5166H21.6429C21.5425 17.3687 21.1408 16.4204 20.5884 15.6717Z" fill="#E83A50"/>
                </svg>
                <span class="logo-text">Se<span>lectel</span></span>
            </a>
            <span class="header-badge">Информация об организации</span>
        </div>


        <div class="font-selector">
            <label for="fontSelect">Шрифт:</label>
            <select id="fontSelect">
{font_options}            </select>
        </div>
    </header>

    <div class="container">
        <section class="hero">

            <div class="hero-content">
                <h1>АО «Сеть Дата-Центров <span class="accent">«Селектел»</span></h1>
                <p>Ведущий российский провайдер IT-инфраструктуры. Компания предоставляет облачные сервисы, выделенные серверы и услуги дата-центров.</p>
                <div class="hero-stats">
                    <div class="hero-stat">
                        <span class="number">31 000+</span>

                        <span class="label">Клиентов</span>
                    </div>
                    <div class="hero-stat">

                        <span class="number">6</span>
                        <span class="label">Дата-центров</span>
                    </div>
                    <div class="hero-stat">
                        <span class="number">2008</span>
                        <span class="label">Год основания</span>
                    </div>
                </div>
            </div>
        </section>


        <h2 class="section-title">Информация об организации</h2>
        <div class="info-grid">
{info_items}
        </div>
    </div>
    

    <footer class="footer">
        <p>
            Сгенерировано: {datetime.now().strftime('%d.%m.%Y %H:%M:%S')} &nbsp;·&nbsp; 
            <span class="highlight">Программа-генератор HTML</span> &nbsp;·&nbsp; 
            <a href="https://selectel.ru/" target="_blank" class="footer-link">АО «Сеть Дата-Центров «Селектел»</a>
        </p>
    </footer>



















    <script>
        const fontSelect = document.getElementById('fontSelect');
        const body = document.body;

        fontSelect.addEventListener('change', function() {{

            const fontFamily = this.value;
            body.style.fontFamily = fontFamily;
        }});

    </script>
</body>
</html>
'''
    
    #file generate 
    date_str = datetime.now().strftime('%d%m%y')
    output_path = os.path.join(output_dir, f'index_{date_str}.html')
    
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write(html_content)
    
    print(f"HTML-страница успешно сгенерирована ")
    print(f"   Файл: {output_path}")
    print(f"   Откройте его в браузере для просмотра.")
    print(f"\n Информация:")
    print(f"   - Организация: {company_data.get('Полное наименование', 'Не указано')}")
    print(f"   - Загружено шрифтов: {len(fonts)}")
    print(f"   - Основной шрифт: {default_font['name']}")


def main():
    print("=" * 50)
    print("ГЕНЕРАТОР HTML-СТРАНИЦЫ В СТИЛЕ SELECTEL")
    print("=" * 50)
    print()
    
    base_dir = os.path.dirname(os.path.abspath(__file__))
    data_file = os.path.join(base_dir, 'data', 'company_info.txt')
    fonts_file = os.path.join(base_dir, 'fonts', 'fonts_list.txt')
    output_dir = os.path.join(base_dir, 'output')

    
    print("Чтение данных...")
    company_data = read_company_info(data_file)
    fonts = read_fonts(fonts_file)

    
    print(f"   - Загружено полей: {len(company_data)}")

    print(f"   - Загружено шрифтов: {len(fonts)}")
    print()
    
    print("Генерация HTML-страницы...")
    generate_html(company_data, fonts, output_dir)

    
    print()
    print("=" * 50)
    print("ГОТОВО!")
    print("=" * 50)

if __name__ == '__main__':
    main()
