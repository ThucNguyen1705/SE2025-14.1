try:
    from deep_translator import GoogleTranslator
except Exception:  # pragma: no cover
    GoogleTranslator = None
import re
import unicodedata

# ==============================================================================
# BẢNG ÁNH XẠ (MAPPING): Tên địa danh Việt Nam -> Prompt Tiếng Anh mô tả chi tiết
# ==============================================================================
PLACE_MAPPING = {
    # --- ĐỊA DANH BẠN HỎI CỤ THỂ ---
    "suối mỡ": "Suoi Mo stream, Bac Giang, scenic waterfall, rocky stream, lush green forest, ancient temple",
    "bắc giang": "Bac Giang province, lychee hills, rural scenery",

    # ========================
    # 1. THÀNH PHỐ LỚN
    # ========================
    "hà nội": "Hanoi city, vietnam, old quarter, french colonial architecture, busy streets",
    "ha noi": "Hanoi city, vietnam, old quarter, french colonial architecture, busy streets",
    "hanoi": "Hanoi city, vietnam, old quarter, french colonial architecture, busy streets",
    
    "hồ chí minh": "Ho Chi Minh City, Saigon, modern skyscrapers, Bitexco tower, bustling night life",
    "ho chi minh": "Ho Chi Minh City, Saigon, modern skyscrapers, Bitexco tower, bustling night life",
    "hcm": "Ho Chi Minh City, Saigon",
    "saigon": "Saigon, Ho Chi Minh City, colonial architecture mixed with modern",
    "sài gòn": "Saigon, Ho Chi Minh City, colonial architecture mixed with modern",
    
    "đà nẵng": "Da Nang city, Dragon Bridge, modern coastal city, han river",
    "da nang": "Da Nang city, Dragon Bridge, modern coastal city, han river",
    "danang": "Da Nang city, Dragon Bridge, modern coastal city, han river",
    
    "hải phòng": "Hai Phong city, port city, red flamboyant flowers, colonial architecture",
    "hai phong": "Hai Phong city, port city, red flamboyant flowers",
    
    "cần thơ": "Can Tho city, Mekong Delta, floating market, river life",
    "can tho": "Can Tho city, Mekong Delta, floating market, river life",

    # ========================
    # 2. ĐỊA DANH CỤ THỂ TẠI HÀ NỘI & TP.HCM
    # ========================
    "hồ gươm": "Hoan Kiem Lake, Hanoi, Turtle Tower, red bridge, scenic",
    "hồ hoàn kiếm": "Hoan Kiem Lake, Hanoi, Turtle Tower, red bridge",
    "hoan kiem": "Hoan Kiem district, Hanoi, old streets",
    "ba đình": "Ba Dinh square, Hanoi, political center, wide streets",
    "lăng bác": "Ho Chi Minh Mausoleum, Hanoi, grand granite building, solemn",
    "lăng chủ tịch hồ chí minh": "Ho Chi Minh Mausoleum, Hanoi",
    "văn miếu": "Temple of Literature Hanoi, ancient vietnamese architecture, gardens",
    "hồ tây": "West Lake Hanoi, sunset, vast lake, pagoda nearby",
    
    "chợ bến thành": "Ben Thanh Market, Saigon, clock tower, bustling market entrance",
    "ben thanh": "Ben Thanh Market, Saigon",
    "nhà rồng": "Nha Rong Harbor, Ho Chi Minh City, colonial building by the river",
    "địa đạo củ chi": "Cu Chi Tunnels, vietnam war history, jungle, underground tunnels",
    "cu chi": "Cu Chi Tunnels, jungle",
    "cần giờ": "Can Gio Mangrove Forest, biosphere reserve, monkeys, swamp",

    # ========================Để xong chưa Tiến , tìm được ảnh lỗi chưa 
    # 3. MIỀN BẮC (NÚI & VỊNH)
    # ========================
    "hạ long": "Halong Bay, limestone islands, emerald water, traditional junk boats",
    "halong bay": "Halong Bay, limestone islands, emerald water, aerial view",
    "vịnh hạ long": "Halong Bay, limestone karsts, unesco heritage",
    
    "sapa": "Sapa, vietnam, terraced rice fields, misty mountains, ethnic minority village",
    "sa pa": "Sapa, fansipan mountain, rice terraces",
    "fansipan": "Fansipan summit, roof of indochina, clouds, statue, mountain peak",
    "phan xi păng": "Fansipan summit, mountain peak",
    
    "ninh bình": "Ninh Binh, Tam Coc, limestone mountains on land, river, sampan boats",
    "tràng an": "Trang An scenic landscape, Ninh Binh, limestone karst, caves",
    "tam cốc": "Tam Coc, Ninh Binh, rice fields, river winding through mountains",
    "bái đính": "Bai Dinh Pagoda, massive buddhist temple complex, vietnam",
    
    "hà giang": "Ha Giang loop, ma pi leng pass, majestic rocky mountains, winding roads",
    "đồng văn": "Dong Van Karst Plateau, rocky mountains, stone fences",
    "mèo vạc": "Meo Vac, Ha Giang, mountain pass, rugged terrain",
    "mã pí lèng": "Ma Pi Leng pass, deep canyon, winding road, Ha Giang",
    "hoàng su phì": "Hoang Su Phi, golden terraced rice fields, harvest season",
    
    "mù cang chải": "Mu Cang Chai, majestic rice terraces, golden color, mountains",
    "tà xùa": "Ta Xua, sea of clouds, mountain ridge, dinosaur spine",
    "yên tử": "Yen Tu mountain, ancient pagoda on peak, misty forest",
    "ba bể": "Ba Be Lake, national park, large lake surrounded by mountains and forest",
    "thác bản giốc": "Ban Gioc Waterfall, massive waterfall, border vietnam china, blue water",
    "cát bà": "Cat Ba island, limestone karst, beach, lan ha bay",
    "cô tô": "Co To island, pristine beach, blue sea",
    "mộc châu": "Moc Chau plateau, tea hills, green fields, plum flowers",
    "mai châu": "Mai Chau valley, stilt houses, peaceful rice fields",

    # ========================OK r nhá 
    # 4. MIỀN TRUNG (DI SẢN & BIỂN)
    # ========================
    "huế": "Hue Imperial City, citadel, ancient palace, red gates, lotus lake",
    "thừa thiên huế": "Thua Thien Hue province, perfume river, ancient architecture",
    "hội an": "Hoi An Ancient Town, yellow walls, colorful lanterns, night street, river",
    "mỹ sơn": "My Son Sanctuary, ancient cham ruins, brick towers, jungle",
    
    "cầu vàng": "Golden Bridge, Ba Na Hills, giant stone hands holding bridge, foggy",
    "bà nà": "Ba Na Hills, french village on mountain, cable car",
    
    "phong nha": "Phong Nha Ke Bang, giant cave, stalactites, underground river",
    "quảng bình": "Quang Binh, Son Doong cave, caves, jungle",
    
    "lý sơn": "Ly Son island, volcanic rocks, garlic fields, blue sea",
    "quy nhơn": "Quy Nhon, coastal city, ky co beach, eo gio",
    "eo gió": "Eo Gio, Quy Nhon, rocky cliff, sea view, windy",
    "kỳ co": "Ky Co beach, turquoise water, white sand, Quy Nhon",
    "gành đá đĩa": "Ganh Da Dia, Phu Yen, basalt columns, honeycomb rocks, seashore",
    "phú yên": "Phu Yen, green grass yellow flowers, coastal scenery",
    
    "nha trang": "Nha Trang beach, coastal city, blue ocean, vinpearl",
    "cam ranh": "Cam Ranh bay, pristine beach, blue water",
    
    "mũi né": "Mui Ne, red sand dunes, white sand dunes, desert like landscape, jeep",
    "phan thiết": "Phan Thiet, fishing harbor, colorful boats",

    # ========================
    # 5. TÂY NGUYÊN
    # ========================
    "đà lạt": "Da Lat, pine forest, flower gardens, french villas, foggy lake",
    "hồ xuân hương": "Xuan Huong lake, Da Lat, swan boats, city center",
    "langbiang": "Langbiang mountain, Da Lat, pine trees, view from top",
    "buôn ma thuột": "Buon Ma Thuot, coffee capital, waterfalls, elephants",
    "dray nur": "Dray Nur waterfall, massive waterfall, central highlands",
    "biển hồ": "T'Nung Lake, Pleiku, Sea Lake, pine forest bank",
    "măng đen": "Mang Den, Kon Tum, pine forest, cool weather, lakes, villas",
    "nhà rông": "Nha Rong, traditional communal house, tall roof, central highlands",

    # ========================
    # 6. MIỀN NAM & MIỀN TÂY
    # ========================
    "phú quốc": "Phu Quoc island, tropical beach, white sand, coconut trees, sunset",
    "côn đảo": "Con Dao islands, pristine beach, historical prison, turtle conservation",
    "vũng tàu": "Vung Tau, coastal city, jesus statue on mountain, beach",
    
    "tây ninh": "Tay Ninh, Cao Dai temple, colorful religious architecture",
    "núi bà đen": "Ba Den Mountain, Tay Ninh, clouds, cable car, temples",
    
    "chợ nổi": "Mekong Delta floating market, boats with fruits, river life",
    "cái răng": "Cai Rang floating market, Can Tho, many boats, trading",
    "rừng tràm": "Tra Su cajuput forest, An Giang, green duckweed, boat tour",
    "châu đốc": "Chau Doc, An Giang, Sam mountain, temples",
    "mũi cà mau": "Cape Ca Mau, southern tip of vietnam, mangrove forest, landmark",
    "bạc liêu": "Bac Lieu, wind power field, turbines in sea",
    "nhà công tử bạc liêu": "Bac Lieu Prince House, french colonial mansion, luxury",
    "sóc trăng": "Soc Trang, khmer pagodas, bat pagoda, floating market",
    "chùa dơi": "Bat Pagoda, Soc Trang, khmer architecture, garden",

    # ========================
    # 7. CÁC TỈNH THÀNH (MAPPING CHUNG)
    # ========================
    "cao bằng": "Cao Bang, Ban Gioc waterfall, mountains, river",
    "bắc kạn": "Bac Kan, Ba Be lake, forest",
    "tuyên quang": "Tuyen Quang, mountains, rural scenery",
    "lào cai": "Lao Cai province, mountains, border gate",
    "điện biên": "Dien Bien Phu, historical battlefield, valley, mountains",
    "lai châu": "Lai Chau, majestic mountains, clouds, terrace fields",
    "sơn la": "Son La, moc chau plateau, green hills",
    "yên bái": "Yen Bai, Mu Cang Chai, rice terraces",
    "thái nguyên": "Thai Nguyen, tea hills, green plantations",
    "lạng sơn": "Lang Son, mountains, border caves",
    "quảng ninh": "Quang Ninh, Halong Bay, coastal city",
    "bắc ninh": "Bac Ninh, traditional temples, folk songs",
    "hải dương": "Hai Duong, rural vietnam, red river delta",
    "hưng yên": "Hung Yen, ancient village, lotus ponds",
    "thái bình": "Thai Binh, endless rice fields, rural scenery",
    "nam định": "Nam Dinh, catholic churches, rural coast",
    "hà nam": "Ha Nam, Tam Chuc pagoda, limestone mountains",
    "vĩnh phúc": "Vinh Phuc, Tam Dao, mountains",
    "phú thọ": "Phu Tho, tea hills, Hung King temple",

    "thanh hóa": "Thanh Hoa, Sam Son beach, citadel",
    "nghệ an": "Nghe An, Sen village, sunflower field",
    "hà tĩnh": "Ha Tinh, Thien Cam beach, mountains",
    "quảng trị": "Quang Tri, historical sites, bridge",
    "quảng nam": "Quang Nam, Hoi An, My Son sanctuary",
    "quảng ngãi": "Quang Ngai, Ly Son island, coast",
    "bình định": "Binh Dinh, Quy Nhon, beaches",
    "khánh hòa": "Khanh Hoa, Nha Trang, islands",
    "ninh thuận": "Ninh Thuan, sheep fields, grape gardens, coastal road, wind turbines",
    "bình thuận": "Binh Thuan, Mui Ne, dragon fruit gardens",
#prompt trên đây hả Lấy 
    "kon tum": "Kon Tum, wooden church, communal house",
    "gia lai": "Gia Lai, Pleiku, sea lake, pine forest",
    "đắk lắk": "Dak Lak, coffee plantations, waterfalls",
    "đắk nông": "Dak Nong, geopark, volcanic caves, waterfalls",
    "lâm đồng": "Lam Dong, Da Lat, flowers, hills",

    "bình phước": "Binh Phuoc, rubber tree forest, red soil",
    "bình dương": "Binh Duong, industrial parks, new city",
    "đồng nai": "Dong Nai, river, national park",

    "long an": "Long An, floating village, lotus fields",
    "tiền giang": "Tien Giang, fruit orchards, mekong river",
    "bến tre": "Ben Tre, coconut kingdom, river canals, boats",
    "trà vinh": "Tra Vinh, khmer temples, ba om pond",
    "vĩnh long": "Vinh Long, fruit gardens, homestay",
    "đồng tháp": "Dong Thap, lotus fields, sa dec flower village, tram chim",
    "an giang": "An Giang, palm trees, rice fields, mountains",
    "kiên giang": "Kien Giang, Phu Quoc, islands",
    "hậu giang": "Hau Giang, lung ngoc hoang forest, canal",

    # ========================
    # 8. TỪ KHÓA CHUNG
    # ========================
    "việt nam": "Vietnam, southeast asia scenery, tropical",
    "vietnam": "Vietnam, southeast asia scenery, tropical",
    "mê kông": "Mekong Delta, river, boats, tropical",
    "tây bắc": "Northwest Vietnam, high mountains, ethnic culture",
    "tây nguyên": "Central Highlands Vietnam, red soil, coffee, gong culture",
    "đông nam bộ": "Southeast Vietnam, rubber forests",
}


def optimize_place_names(text):
    """
    Tìm tên địa danh tiếng Việt trong text và thay thế bằng Prompt tiếng Anh xịn.
    """
    if not text:
        return ""
    
    text_processed = str(text) # Đảm bảo là string
    text_lower = text_processed.lower()
    
    # Sắp xếp key theo độ dài giảm dần để ưu tiên từ cụ thể (Vịnh Hạ Long trước Hạ Long)
    sorted_places = sorted(PLACE_MAPPING.keys(), key=len, reverse=True)
    
    for place in sorted_places:
        if place in text_lower:
            # Thay thế tên tiếng Việt bằng Prompt tiếng Anh
            # Dùng regex để replace case-insensitive
            pattern = re.compile(re.escape(place), re.IGNORECASE)
            text_processed = pattern.sub(PLACE_MAPPING[place], text_processed)
            
    return text_processed

def remove_accents(input_str):
    """Chuyển tiếng Việt có dấu thành không dấu (fallback)."""
    if not input_str:
        return ""
    s1 = unicodedata.normalize('NFKD', str(input_str))
    return "".join([c for c in s1 if not unicodedata.combining(c)])

def translate_to_english(text):
    """
    Dịch Prompt từ Tiếng Việt (hoặc lẫn lộn) sang Tiếng Anh chuẩn cho AI vẽ.
    Thay vì giữ nguyên tên địa danh, nó sẽ thay bằng mô tả.
    """
    if not text or not str(text).strip():
        return text

    try:
        # 1. Kiểm tra thư viện
        if GoogleTranslator is None:
            print("⚠️ deep_translator is not installed; returning optimized text only")
            return optimize_place_names(text)

        # 2. Thay thế địa danh bằng Mô tả tiếng Anh TRƯỚC khi dịch
        # Ví dụ: "Vẽ Suối Mỡ" -> "Vẽ Suoi Mo stream, Bac Giang, scenic waterfall..."
        optimized_text = optimize_place_names(text)
        
        # 3. Dịch các từ còn lại (như "Vẽ", "buổi chiều", "đẹp lung linh") sang tiếng Anh
        translator = GoogleTranslator(source_language='auto', target_language='en')
        translated = translator.translate(optimized_text)
        
        # 4. Thêm hậu tố định hướng style nếu cần
        if translated and "vietnam" not in translated.lower():
            translated += ", vietnam style"

        print(f"🇻🇳 Input: {text}")
        print(f"🇺🇸 Prompt gửi AI: {translated}")
        return translated
    
    except Exception as e:
        print(f"⚠️ Lỗi dịch: {e}, dùng phương án dự phòng xóa dấu")
        return remove_accents(text)

# Giữ lại hàm cũ để tránh lỗi import nếu main.py chưa sửa kịp, nhưng trỏ về hàm mới
translate_to_vietnamese = translate_to_english