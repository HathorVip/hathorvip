import streamlit as st
import json
import os
import base64
from datetime import datetime

st.set_page_config(
    page_title="Elite Models Directory",
    page_icon="✨",
    layout="wide",
    initial_sidebar_state="collapsed"
)

DB_FILE = "models_database.json"
ADMIN_PASSWORD = "ChangeThisPassword123!"  # CHANGE THIS TO YOUR OWN SECURE PASSWORD
LOGO_PATH = "logo.png"  # Put your logo file in the same folder as this script

def get_base64_image(image_path):
    """Convert local image to base64 for HTML embedding"""
    try:
        with open(image_path, "rb") as img_file:
            return base64.b64encode(img_file.read()).decode()
    except FileNotFoundError:
        return None

def load_database():
    if os.path.exists(DB_FILE):
        with open(DB_FILE, 'r') as f:
            return json.load(f)
    else:
        return {
            'contact_info': {
                'phone': '+1 (555) 000-0000',
                'telegram': 'houseofhathor'
            },
            'models': []
        }

def save_database(data):
    with open(DB_FILE, 'w') as f:
        json.dump(data, f, indent=2)

db = load_database()
models_data = db['models']
contact_info = db.get('contact_info', {
    'phone': '+1 (234) 567-8900',
    'whatsapp': '1234567890',
    'telegram': 'yourusername',
    'sms': '+1234567890'
})

if 'selected_model_id' not in st.session_state:
    st.session_state.selected_model_id = None
if 'page' not in st.session_state:
    st.session_state.page = 'home'
if 'admin_logged_in' not in st.session_state:
    st.session_state.admin_logged_in = False
if 'show_welcome' not in st.session_state:
    st.session_state.show_welcome = True
if 'show_contact_modal' not in st.session_state:
    st.session_state.show_contact_modal = False

# Luxurious, Decadent CSS with Rich Textures
st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Bodoni+Moda:ital,wght@0,400;0,500;0,600;0,700;0,800;0,900;1,400;1,500;1,600&family=Italiana&family=Cinzel:wght@400;500;600;700;800;900&family=Lora:ital,wght@0,400;0,500;0,600;0,700;1,400;1,500;1,600&display=swap');

    /* Rich, Opulent Background - clean and elegant */
    [data-testid="stAppViewContainer"] {
        background: #0a0a0a;
        position: relative;
    }

    /* Remove papyrus texture - keep it clean */
    [data-testid="stAppViewContainer"]::before {
        content: '';
        position: fixed;
        top: 0;
        left: 0;
        right: 0;
        bottom: 0;
        background: transparent;
        pointer-events: none;
        z-index: 0;
    }

    /* Elegant gold frame border - matching logo style */
    [data-testid="stAppViewContainer"]::after {
        content: '';
        position: fixed;
        top: 0;
        left: 0;
        right: 0;
        bottom: 0;
        border: 2px solid rgba(212, 175, 55, 0.3);
        margin: 20px;
        pointer-events: none;
        z-index: 0;
        box-shadow: 
            inset 0 0 0 1px rgba(212, 175, 55, 0.15),
            0 0 20px rgba(212, 175, 55, 0.1);
    }

    /* Welcome page styles */
    .welcome-page {
        display: flex;
        flex-direction: column;
        align-items: center;
        justify-content: flex-start;
        min-height: 50vh;
        text-align: center;
        animation: fadeIn 1.5s ease-in;
        padding-top: 0;
        margin-top: 0;
    }

    @keyframes fadeIn {
        from { opacity: 0; }
        to { opacity: 1; }
    }

    .welcome-logo {
        margin-bottom: 0.8rem;
        animation: fadeInScale 2s ease-out;
    }

    @keyframes fadeInScale {
        from {
            opacity: 0;
            transform: scale(0.8);
        }
        to {
            opacity: 1;
            transform: scale(1);
        }
    }

    .welcome-catchline {
        font-family: 'Bodoni Moda', serif;
        font-size: 2.5rem;
        font-weight: 400;
        font-style: italic;
        color: #d4af37;
        margin: 0.5rem 0 0.5rem 0;
        letter-spacing: 0.05em;
        line-height: 1.3;
        animation: fadeInUp 2s ease-out 0.5s both;
    }

    @keyframes fadeInUp {
        from {
            opacity: 0;
            transform: translateY(30px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }

    .welcome-tagline {
        font-family: 'Lora', serif;
        font-size: 1rem;
        color: #c9b896;
        margin: 0.8rem 0 1.5rem 0;
        letter-spacing: 0.15em;
        text-transform: uppercase;
        font-weight: 400;
        animation: fadeInUp 2s ease-out 1s both;
    }

    .welcome-enter-btn {
        margin-top: 0.8rem;
        animation: fadeInUp 2s ease-out 1.5s both;
    }

    .welcome-divider {
        width: 250px;
        height: 1px;
        background: linear-gradient(90deg, transparent, #d4af37, transparent);
        margin: 0.8rem auto;
        position: relative;
        animation: expandWidth 2s ease-out 1.2s both;
    }

    @keyframes expandWidth {
        from { width: 0; }
        to { width: 250px; }
    }

    .welcome-divider::before,
    .welcome-divider::after {
        content: '◆';
        position: absolute;
        top: -10px;
        color: #d4af37;
        font-size: 0.7rem;
    }

    .welcome-divider::before {
        left: -12px;
    }

    .welcome-divider::after {
        right: -12px;
    }

    /* Contact Modal Styles */
    .contact-modal {
        display: none;
        position: fixed;
        z-index: 9999;
        left: 0;
        top: 0;
        width: 100%;
        height: 100%;
        background: rgba(0, 0, 0, 0.85);
        backdrop-filter: blur(10px);
        animation: fadeIn 0.3s ease;
    }

    .contact-modal.show {
        display: flex;
        align-items: center;
        justify-content: center;
    }

    .contact-modal-content {
        background: linear-gradient(135deg, rgba(20, 20, 20, 0.95), rgba(30, 30, 30, 0.95));
        border: 2px solid rgba(212, 175, 55, 0.5);
        padding: 3rem 4rem;
        max-width: 600px;
        width: 90%;
        position: relative;
        animation: slideUp 0.4s ease;
        box-shadow: 0 20px 80px rgba(212, 175, 55, 0.3);
    }

    @keyframes slideUp {
        from {
            opacity: 0;
            transform: translateY(50px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }

    .contact-close {
        position: absolute;
        top: 1.5rem;
        right: 2rem;
        font-size: 2rem;
        color: #d4af37;
        cursor: pointer;
        transition: all 0.3s ease;
        line-height: 1;
    }

    .contact-close:hover {
        color: #f4e4c1;
        transform: rotate(90deg);
    }

    .contact-title {
        font-family: 'Cinzel', serif;
        font-size: 2.2rem;
        color: #d4af37;
        text-align: center;
        margin-bottom: 1rem;
        letter-spacing: 0.1em;
    }

    .contact-subtitle {
        font-family: 'Lora', serif;
        font-size: 1rem;
        color: #c9b896;
        text-align: center;
        margin-bottom: 2.5rem;
        font-style: italic;
        letter-spacing: 0.05em;
    }

    .contact-option {
        display: flex;
        align-items: center;
        padding: 1.2rem 1.5rem;
        margin: 1rem 0;
        background: rgba(25, 25, 25, 0.6);
        border: 1px solid rgba(212, 175, 55, 0.3);
        transition: all 0.3s ease;
        cursor: pointer;
        text-decoration: none;
        color: inherit;
    }

    .contact-option:hover {
        background: rgba(212, 175, 55, 0.15);
        border-color: #d4af37;
        transform: translateX(5px);
        box-shadow: 0 5px 20px rgba(212, 175, 55, 0.2);
    }

    .contact-icon {
        font-size: 1.8rem;
        margin-right: 1.5rem;
        min-width: 40px;
        text-align: center;
    }

    .contact-info {
        flex: 1;
    }

    .contact-label {
        font-family: 'Cinzel', serif;
        font-size: 0.9rem;
        color: #d4af37;
        text-transform: uppercase;
        letter-spacing: 0.15em;
        margin-bottom: 0.3rem;
    }

    .contact-value {
        font-family: 'Lora', serif;
        font-size: 1.1rem;
        color: #f5f5f5;
        letter-spacing: 0.05em;
    }

    .contact-divider {
        width: 150px;
        height: 1px;
        background: linear-gradient(90deg, transparent, #d4af37, transparent);
        margin: 2rem auto;
    }

    /* Hide Streamlit branding */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}

    /* Luxurious Title - Bodoni for classic elegance */
    .luxury-title {
        font-family: 'Bodoni Moda', serif;
        text-align: center;
        font-size: 7rem;
        font-weight: 700;
        letter-spacing: 0.15em;
        margin: 4rem 0 2rem 0;
        background: linear-gradient(135deg, #d4af37 0%, #f4e4c1 50%, #d4af37 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        text-shadow: 0 0 60px rgba(212, 175, 55, 0.3);
        position: relative;
    }

    /* Decorative subtitle */
    .luxury-subtitle {
        font-family: 'Lora', serif;
        text-align: center;
        color: #c9b896;
        font-size: 1.1rem;
        font-weight: 400;
        margin-bottom: 4rem;
        letter-spacing: 0.4em;
        text-transform: uppercase;
        font-style: italic;
    }

    /* Welcome section - more refined */
    .welcome-section {
        max-width: 900px;
        margin: 3rem auto 5rem auto;
        padding: 4rem 5rem;
        background: rgba(15, 15, 15, 0.6);
        border: 2px solid rgba(212, 175, 55, 0.3);
        border-radius: 0;
        box-shadow:
            0 0 80px rgba(212, 175, 55, 0.15),
            inset 0 1px 0 rgba(255, 255, 255, 0.05);
        position: relative;
        backdrop-filter: blur(10px);
    }

    .welcome-section::before,
    .welcome-section::after {
        content: '◆';
        position: absolute;
        color: #d4af37;
        font-size: 1.5rem;
        opacity: 0.6;
    }

    .welcome-section::before {
        top: -15px;
        left: 50%;
        transform: translateX(-50%);
    }

    .welcome-section::after {
        bottom: -15px;
        left: 50%;
        transform: translateX(-50%);
    }

    .welcome-heading {
        font-family: 'Cinzel', serif;
        font-size: 2.8rem;
        font-weight: 600;
        color: #d4af37;
        text-align: center;
        margin-bottom: 2rem;
        letter-spacing: 0.08em;
    }

    /* Mobile responsive - prevent awkward wrapping */
    @media (max-width: 768px) {
        .welcome-heading {
            font-size: 1.6rem;
            letter-spacing: 0.04em;
            white-space: nowrap;
        }

        .luxury-title {
            font-size: 4rem !important;
            letter-spacing: 0.1em !important;
        }

        .section-header {
            font-size: 1.8rem !important;
            letter-spacing: 0.1em !important;
        }

        .profile-header {
            font-size: 2.5rem !important;
            letter-spacing: 0.03em !important;
        }

        .welcome-catchline {
            font-size: 1.8rem !important;
            letter-spacing: 0.03em !important;
        }

        .contact-title {
            font-size: 1.8rem !important;
            letter-spacing: 0.1em !important;
        }
    }

    @media (max-width: 600px) {
        .welcome-heading {
            font-size: 1.3rem;
            letter-spacing: 0.03em;
            white-space: nowrap;
        }

        /* Fix logo centering on mobile */
        .welcome-logo img,
        .welcome-page img {
            transform: scale(0.85) !important;
            max-width: 85% !important;
            margin-left: auto !important;
            margin-right: auto !important;
            display: block !important;
        }

        /* Hide decorative page border on mobile */
        [data-testid="stAppViewContainer"]::after {
            display: none !important;
        }

        /* Tighten welcome section on mobile */
        .welcome-section {
            padding: 1rem !important;
            max-width: 100% !important;
        }

        .welcome-text {
            font-size: 0.95rem !important;
            line-height: 1.6 !important;
            padding: 0 0.5rem !important;
        }
    }

    @media (max-width: 480px) {
        .welcome-heading {
            font-size: 1.2rem;
            letter-spacing: 0.02em;
            white-space: normal;
            line-height: 1.3;
        }

        .luxury-title {
            font-size: 3rem !important;
            letter-spacing: 0.05em !important;
        }

        .section-header {
            font-size: 1.4rem !important;
            letter-spacing: 0.08em !important;
            margin-bottom: 0.5rem !important;
        }

        .profile-header {
            font-size: 1.8rem !important;
            letter-spacing: 0.02em !important;
            line-height: 1.2 !important;
        }

        .welcome-catchline {
            font-size: 1.2rem !important;
            letter-spacing: 0.02em !important;
        }

        .contact-title {
            font-size: 1.5rem !important;
            letter-spacing: 0.08em !important;
        }

        .welcome-text {
            font-size: 0.9rem !important;
            line-height: 1.6 !important;
            padding: 0 !important;
        }

        .profile-bio {
            font-size: 0.95rem !important;
            line-height: 1.6 !important;
            padding: 0 !important;
        }

        /* Fix logo centering on mobile */
        img {
            transform: scale(0.8) !important;
            max-width: 90% !important;
        }

        /* Profile page mobile cleanup - more aggressive */
        .profile-header {
            font-size: 1.6rem !important;
            margin-bottom: 0.5rem !important;
            line-height: 1.2 !important;
        }

        .profile-specialty {
            font-size: 0.75rem !important;
            letter-spacing: 0.15em !important;
            margin-bottom: 0.8rem !important;
        }

        .profile-detail {
            font-size: 0.85rem !important;
            padding: 0.4rem 0 !important;
            margin: 0 !important;
        }

        .detail-label {
            font-size: 0.7rem !important;
            margin-bottom: 0.2rem !important;
        }

        /* Physical info table on mobile - single column */
        .physical-info-table {
            padding: 1rem !important;
            margin: 0.5rem 0 !important;
        }

        .physical-info-row {
            grid-template-columns: 1fr !important;
            gap: 0.5rem !important;
            padding: 0.5rem 0 !important;
            margin: 0 !important;
        }

        .physical-info-item {
            padding: 0.5rem 0 !important;
            margin: 0 !important;
        }

        .physical-label {
            font-size: 0.7rem !important;
            margin-bottom: 0.2rem !important;
        }

        .physical-value {
            font-size: 0.9rem !important;
        }

        /* Adjust model cards for mobile */
        .model-card {
            margin-bottom: 1rem !important;
        }

        /* Buttons on mobile */
        .stButton button {
            font-size: 0.85rem !important;
            padding: 0.7rem 1.2rem !important;
            margin: 0.5rem 0 !important;
        }

        /* Contact options on mobile */
        .contact-option {
            padding: 0.8rem !important;
            margin: 0.5rem 0 !important;
        }

        /* Reviews on mobile */
        .review-box {
            padding: 1rem !important;
            margin: 0.5rem 0 !important;
            font-size: 0.9rem !important;
        }

        /* Section headers on mobile */
        .section-subtitle {
            font-size: 0.85rem !important;
            margin-bottom: 0.8rem !important;
        }

        /* Available badge on mobile */
        .available-badge,
        .booked-badge {
            font-size: 0.7rem !important;
            padding: 0.4rem 0.8rem !important;
            letter-spacing: 0.1em !important;
        }

        /* Remove extra spacing on mobile */
        br {
            display: none !important;
        }

        /* Tighten all containers on mobile */
        [data-testid="stVerticalBlock"] > div {
            padding: 0.5rem 0 !important;
        }
    }

    .welcome-text {
        font-family: 'Lora', serif;
        font-size: 1.15rem;
        color: #d4d4d4;
        line-height: 2;
        text-align: center;
        font-weight: 400;
        letter-spacing: 0.02em;
    }

    /* Section headers - more sophisticated */
    .section-header {
        font-family: 'Cinzel', serif;
        color: #d4af37;
        font-size: 2.5rem;
        font-weight: 600;
        text-align: center;
        margin: 5rem 0 1rem 0;
        letter-spacing: 0.2em;
        text-transform: uppercase;
        position: relative;
    }

    .section-header::after {
        content: '𓆸';
        display: block;
        width: 100%;
        height: auto;
        color: #d4af37;
        font-size: 1.5rem;
        text-align: center;
        margin: 1rem auto 0 auto;
        opacity: 0.6;
    }

    .section-subtitle {
        font-family: 'Lora', serif;
        color: #a89968;
        font-size: 1rem;
        text-align: center;
        margin-bottom: 3rem;
        font-style: italic;
        letter-spacing: 0.15em;
    }

    /* Model cards - gallery style */
    .model-card {
        position: relative;
        overflow: hidden;
        border: 1px solid rgba(212, 175, 55, 0.3);
        transition: all 0.4s cubic-bezier(0.4, 0, 0.2, 1);
        background: rgba(20, 20, 20, 0.4);
        backdrop-filter: blur(5px);
        cursor: pointer;
        box-shadow: 0 4px 20px rgba(0, 0, 0, 0.3);
    }

    /* Clickable card container */
    .clickable-card {
        position: relative;
        cursor: pointer;
    }

    /* Image container for hover effects */
    .clickable-card [data-testid="stImage"] {
        position: relative;
    }

    /* Hover overlay with VIEW text */
    .clickable-card::after {
        content: 'VIEW';
        position: absolute;
        top: 0;
        left: 0;
        right: 0;
        bottom: 0;
        background: rgba(0, 0, 0, 0.7);
        display: flex;
        align-items: center;
        justify-content: center;
        font-family: 'Cinzel', serif;
        font-size: 2rem;
        font-weight: 600;
        color: #d4af37;
        letter-spacing: 0.3em;
        opacity: 0;
        transition: opacity 0.3s ease;
        pointer-events: none;
        z-index: 10;
    }

    .clickable-card:hover::after {
        opacity: 1;
    }

    .clickable-card:hover img {
        transform: scale(1.05);
    }

    .clickable-card img {
        transition: transform 0.4s ease;
    }

    /* Move badge onto image */
    .model-card .available-badge,
    .model-card .booked-badge {
        position: absolute;
        top: 1rem;
        left: 1rem;
        z-index: 15;
    }

    /* Remove rounded corners from all images */
    img {
        border-radius: 0 !important;
    }

    [data-testid="stImage"] img {
        border-radius: 0 !important;
    }

    /* Elegant styling for Streamlit info/alert boxes */
    [data-testid="stAlert"] {
        background: rgba(20, 20, 20, 0.6) !important;
        border: 1px solid rgba(212, 175, 55, 0.3) !important;
        border-left: 3px solid #d4af37 !important;
        border-radius: 0 !important;
        backdrop-filter: blur(10px) !important;
        padding: 0 !important;
    }

    /* Target the inner content */
    [data-testid="stAlert"] > div {
        background: transparent !important;
        border: none !important;
        padding: 1.5rem !important;
    }

    /* Text styling */
    [data-testid="stAlert"] p,
    [data-testid="stMarkdownContainer"] p {
        color: #d4d4d4 !important;
        font-family: 'Lora', serif !important;
        font-size: 1rem !important;
        letter-spacing: 0.02em !important;
    }

    /* Icon color */
    [data-testid="stAlert"] svg {
        color: #d4af37 !important;
        fill: #d4af37 !important;
    }

    /* Button styling - prevent color override */
    button[kind="primary"],
    button[kind="secondary"],
    .stButton button {
        color: #0a0a0a !important;
    }

    button[kind="primary"] p,
    button[kind="secondary"] p,
    .stButton button p {
        color: #0a0a0a !important;
    }

    /* Lightbox Gallery Styles */
    .lightbox {
        display: none;
        position: fixed;
        z-index: 999999;
        top: 0;
        left: 0;
        width: 100%;
        height: 100%;
        background: rgba(0, 0, 0, 0.95);
        justify-content: center;
        align-items: center;
        animation: fadeIn 0.3s ease;
    }

    .lightbox.active {
        display: flex;
    }

    .lightbox-content {
        max-width: 90%;
        max-height: 90%;
        object-fit: contain;
        animation: zoomIn 0.3s ease;
    }

    .lightbox-close {
        position: absolute;
        top: 2rem;
        right: 2rem;
        font-size: 3rem;
        color: #d4af37;
        cursor: pointer;
        transition: all 0.3s ease;
        z-index: 1000000;
    }

    .lightbox-close:hover {
        transform: rotate(90deg);
        color: #f4e4c1;
    }

    @keyframes zoomIn {
        from { transform: scale(0.8); opacity: 0; }
        to { transform: scale(1); opacity: 1; }
    }

    /* Clickable images indicator */
    .gallery-image-wrapper {
        position: relative;
        cursor: pointer;
        overflow: hidden;
    }

    .gallery-image-wrapper::after {
        content: '🔍';
        position: absolute;
        top: 50%;
        left: 50%;
        transform: translate(-50%, -50%);
        font-size: 2rem;
        opacity: 0;
        transition: opacity 0.3s ease;
        pointer-events: none;
    }

    .gallery-image-wrapper:hover::after {
        opacity: 1;
    }

    .gallery-image-wrapper:hover img {
        transform: scale(1.05);
        filter: brightness(0.7);
    }

    .gallery-image-wrapper img {
        transition: all 0.3s ease;
    }

    /* Floating Back to Top Button */
    .back-to-top {
        position: fixed;
        bottom: 2rem;
        right: 2rem;
        width: 50px;
        height: 50px;
        background: linear-gradient(135deg, #d4af37, #f4e4c1);
        border-radius: 50%;
        display: flex;
        align-items: center;
        justify-content: center;
        cursor: pointer;
        opacity: 0;
        transform: translateY(100px);
        transition: all 0.3s ease;
        z-index: 9999;
        box-shadow: 0 4px 20px rgba(212, 175, 55, 0.4);
    }

    .back-to-top.visible {
        opacity: 1;
        transform: translateY(0);
    }

    .back-to-top:hover {
        transform: translateY(-5px);
        box-shadow: 0 8px 30px rgba(212, 175, 55, 0.6);
    }

    .back-to-top::before {
        content: '↑';
        font-size: 1.5rem;
        color: #0a0a0a;
        font-weight: bold;
    }

    /* Smooth Scroll Fade-in Animations */
    .fade-in {
        opacity: 0;
        transform: translateY(30px);
        animation: fadeInUp 0.6s ease forwards;
    }

    .fade-in-delay-1 {
        animation-delay: 0.1s;
    }

    .fade-in-delay-2 {
        animation-delay: 0.2s;
    }

    .fade-in-delay-3 {
        animation-delay: 0.3s;
    }

    @keyframes fadeInUp {
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }

    /* Enhanced Hover Effects */
    .model-card {
        transition: all 0.4s cubic-bezier(0.4, 0, 0.2, 1);
    }

    .model-card:hover {
        transform: translateY(-8px);
        box-shadow: 0 20px 60px rgba(212, 175, 55, 0.3);
        border-color: rgba(212, 175, 55, 0.6);
    }

    /* Skeleton Loading States */
    .skeleton {
        background: linear-gradient(
            90deg,
            rgba(30, 30, 30, 0.4) 0%,
            rgba(50, 50, 50, 0.4) 50%,
            rgba(30, 30, 30, 0.4) 100%
        );
        background-size: 200% 100%;
        animation: shimmer 1.5s infinite;
    }

    @keyframes shimmer {
        0% { background-position: -200% 0; }
        100% { background-position: 200% 0; }
    }

    /* Tighter Vertical Spacing - More aggressive but not too tight */
    .block-container {
        padding-top: 0.8rem !important;
        padding-bottom: 0.8rem !important;
    }

    [data-testid="stVerticalBlock"] {
        gap: 0.5rem !important;
    }

    .section-header {
        margin-top: 1.2rem !important;
        margin-bottom: 0.8rem !important;
    }

    .section-subtitle {
        margin-top: 0.5rem !important;
        margin-bottom: 1rem !important;
    }

    .luxury-divider {
        margin: 1.5rem auto !important;
    }

    /* Reduce spacing in model cards */
    .model-card {
        margin-bottom: 1rem !important;
        padding-bottom: 1rem !important;
    }

    .model-name {
        margin-bottom: 0.5rem !important;
        padding: 0 1rem !important;
    }

    .model-info {
        margin: 0.3rem 0 !important;
        padding: 0 1rem !important;
    }

    /* Tighter profile sections */
    .profile-detail {
        padding: 0.6rem 0 !important;
    }

    .physical-info-row {
        padding: 1rem 0 !important;
    }

    .review-box {
        margin: 1rem 0 !important;
    }

    /* Fix button text being cut off */
    .stButton button {
        height: auto !important;
        min-height: 44px !important;
        padding: 0.75rem 1.5rem !important;
        white-space: normal !important;
        line-height: 1.4 !important;
    }

    .stButton button p {
        margin: 0 !important;
        padding: 0 !important;
    }

    .model-card:hover {
        border-color: rgba(212, 175, 55, 0.6);
        box-shadow: 0 20px 60px rgba(212, 175, 55, 0.2);
        transform: translateY(-5px);
    }

    .model-card::before {
        content: '';
        position: absolute;
        top: 0;
        left: 0;
        right: 0;
        bottom: 0;
        background: linear-gradient(180deg, transparent 0%, rgba(10, 10, 10, 0.8) 100%);
        opacity: 0;
        transition: opacity 0.4s ease;
        pointer-events: none;
        z-index: 1;
    }

    .model-card:hover::before {
        opacity: 1;
    }

    .model-name {
        font-family: 'Cinzel', serif;
        color: #f5f5f5;
        font-size: 1.3rem;
        font-weight: 500;
        margin-top: 1rem;
        letter-spacing: 0.08em;
        text-align: center;
    }

    .model-info {
        font-family: 'Lora', serif;
        color: #d4af37;
        font-size: 0.9rem;
        font-weight: 400;
        margin-top: 0.4rem;
        text-align: center;
        letter-spacing: 0.05em;
    }

    .model-location {
        font-family: 'Lora', serif;
        color: #a89968;
        font-size: 0.85rem;
        font-weight: 400;
        margin-top: 0.3rem;
        text-align: center;
        font-style: italic;
    }

    /* Refined badges */
    .available-badge {
        background: linear-gradient(135deg, #d4af37, #f4e4c1);
        color: #1a1a1a;
        padding: 0.5rem 1.5rem;
        border-radius: 0;
        font-family: 'Lora', serif;
        font-size: 0.7rem;
        font-weight: 600;
        display: inline-block;
        margin-bottom: 0.8rem;
        text-transform: uppercase;
        letter-spacing: 0.2em;
        box-shadow: 0 4px 20px rgba(212, 175, 55, 0.4);
    }

    .booked-badge {
        background: rgba(80, 80, 80, 0.6);
        color: #d4d4d4;
        padding: 0.5rem 1.5rem;
        border-radius: 0;
        font-family: 'Lora', serif;
        font-size: 0.7rem;
        font-weight: 600;
        display: inline-block;
        margin-bottom: 0.8rem;
        text-transform: uppercase;
        letter-spacing: 0.2em;
        border: 1px solid rgba(212, 175, 55, 0.2);
    }

    /* Profile page styling */
    .profile-header {
        font-family: 'Bodoni Moda', serif;
        color: #f5f5f5;
        font-size: 4rem;
        font-weight: 700;
        margin-bottom: 1rem;
        letter-spacing: 0.05em;
    }

    .profile-specialty {
        font-family: 'Cinzel', serif;
        color: #d4af37;
        font-size: 1rem;
        font-weight: 500;
        text-transform: uppercase;
        letter-spacing: 0.3em;
        margin-bottom: 2rem;
    }

    .profile-bio {
        font-family: 'Lora', serif;
        color: #d4d4d4;
        font-size: 1.1rem;
        line-height: 2;
        font-weight: 400;
        letter-spacing: 0.02em;
    }

    .profile-detail {
        font-family: 'Lora', serif;
        color: #c4c4c4;
        font-size: 1rem;
        padding: 0.8rem 0;
        font-weight: 400;
        border-bottom: 1px solid rgba(212, 175, 55, 0.1);
    }

    .detail-label {
        color: #d4af37;
        font-weight: 600;
        letter-spacing: 0.1em;
        text-transform: uppercase;
        font-size: 0.85rem;
    }

    /* Luxurious buttons */
    .stButton > button {
        font-family: 'Lora', serif;
        background: linear-gradient(135deg, #d4af37, #f4e4c1);
        color: #1a1a1a;
        border: none;
        border-radius: 0;
        padding: 1rem 3rem;
        font-weight: 600;
        font-size: 0.85rem;
        text-transform: uppercase;
        letter-spacing: 0.25em;
        box-shadow:
            0 6px 25px rgba(212, 175, 55, 0.3),
            inset 0 1px 0 rgba(255, 255, 255, 0.3);
        transition: all 0.3s ease;
        position: relative;
        overflow: hidden;
    }

    .stButton > button::before {
        content: '';
        position: absolute;
        top: 0;
        left: -100%;
        width: 100%;
        height: 100%;
        background: linear-gradient(90deg, transparent, rgba(255, 255, 255, 0.3), transparent);
        transition: left 0.5s ease;
    }

    .stButton > button:hover::before {
        left: 100%;
    }

    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 10px 35px rgba(212, 175, 55, 0.5);
    }

    /* Input fields - more luxurious */
    .stTextInput input, .stTextArea textarea, .stNumberInput input, .stSelectbox select {
        background: rgba(25, 25, 25, 0.8) !important;
        border: 1px solid rgba(212, 175, 55, 0.4) !important;
        color: #f5f5f5 !important;
        font-family: 'Lora', serif !important;
        border-radius: 0 !important;
        padding: 1rem 1.5rem !important;
        font-size: 1rem !important;
        letter-spacing: 0.05em !important;
        transition: all 0.3s ease !important;
        box-shadow: 0 4px 15px rgba(0, 0, 0, 0.3) !important;
    }

    .stTextInput input::placeholder {
        color: #a89968 !important;
        font-style: italic !important;
        opacity: 0.8 !important;
    }

    .stTextInput input:focus, .stTextArea textarea:focus, .stNumberInput input:focus, .stSelectbox select:focus {
        border-color: #d4af37 !important;
        box-shadow: 0 0 25px rgba(212, 175, 55, 0.3), 0 4px 15px rgba(0, 0, 0, 0.3) !important;
        background: rgba(30, 30, 30, 0.9) !important;
    }

    /* Dropdown styling */
    .stSelectbox > div > div {
        background: rgba(25, 25, 25, 0.8) !important;
        border: 1px solid rgba(212, 175, 55, 0.4) !important;
        border-radius: 0 !important;
    }

    /* Dropdown options */
    [data-baseweb="popover"] {
        background: rgba(20, 20, 20, 0.95) !important;
        border: 1px solid rgba(212, 175, 55, 0.4) !important;
        border-radius: 0 !important;
        backdrop-filter: blur(10px) !important;
    }

    [role="option"] {
        color: #d4d4d4 !important;
        font-family: 'Lora', serif !important;
        padding: 0.8rem 1.5rem !important;
        transition: all 0.2s ease !important;
    }

    [role="option"]:hover {
        background: rgba(212, 175, 55, 0.2) !important;
        color: #d4af37 !important;
    }

    /* Physical info table - more refined */
    .physical-info-table {
        font-family: 'Lora', serif;
        width: 100%;
        margin: 2rem 0;
        background: rgba(20, 20, 20, 0.4);
        border: 2px solid rgba(212, 175, 55, 0.2);
        border-radius: 0;
        padding: 2.5rem;
        box-shadow:
            0 10px 40px rgba(0, 0, 0, 0.5),
            inset 0 1px 0 rgba(255, 255, 255, 0.05);
        backdrop-filter: blur(10px);
    }

    .physical-info-row {
        display: grid;
        grid-template-columns: 1fr 1fr;
        gap: 3rem;
        padding: 1.2rem 0;
        border-bottom: 1px solid rgba(212, 175, 55, 0.1);
    }

    .physical-info-row:last-child {
        border-bottom: none;
    }

    .physical-info-item {
        display: flex;
        justify-content: space-between;
        color: #d4d4d4;
        font-size: 1rem;
    }

    .physical-label {
        color: #a89968;
        font-weight: 400;
        text-transform: uppercase;
        font-size: 0.8rem;
        letter-spacing: 0.15em;
    }

    .physical-value {
        color: #f5f5f5;
        font-weight: 500;
        letter-spacing: 0.05em;
    }

    /* Review styles - more opulent */
    .review-box {
        background: rgba(20, 20, 20, 0.4);
        border: 1px solid rgba(212, 175, 55, 0.2);
        border-radius: 0;
        padding: 2.5rem;
        margin: 2rem 0;
        position: relative;
        box-shadow:
            0 10px 40px rgba(0, 0, 0, 0.5),
            inset 0 1px 0 rgba(255, 255, 255, 0.05);
        backdrop-filter: blur(10px);
    }

    .review-box::before {
        content: '"';
        position: absolute;
        top: -20px;
        left: 30px;
        font-size: 6rem;
        color: #d4af37;
        opacity: 0.2;
        font-family: 'Bodoni Moda', serif;
        font-style: italic;
    }

    .review-rating {
        color: #d4af37;
        font-size: 1.3rem;
        margin-bottom: 1rem;
        letter-spacing: 0.3em;
    }

    .review-date {
        color: #a89968;
        font-size: 0.85rem;
        margin-bottom: 1.5rem;
        font-family: 'Lora', serif;
        font-style: italic;
        letter-spacing: 0.1em;
    }

    .review-text {
        color: #d4d4d4;
        line-height: 2;
        font-size: 1.05rem;
        font-family: 'Lora', serif;
        letter-spacing: 0.02em;
    }

    /* Centered container for cards */
    .centered-gallery {
        max-width: 1400px;
        margin: 0 auto;
    }

    /* Divider */
    .luxury-divider {
        width: 200px;
        height: 1px;
        background: linear-gradient(90deg, transparent, #d4af37, transparent);
        margin: 4rem auto;
        position: relative;
    }

    .luxury-divider::after {
        content: '𓆃';
        position: absolute;
        top: -12px;
        left: 50%;
        transform: translateX(-50%);
        color: #d4af37;
        background: #0a0a0a;
        padding: 0 15px;
        font-size: 1.2rem;
    }

    /* Footer Styles */
    .site-footer {
        margin-top: 4rem;
        padding: 3rem 2rem 2rem 2rem;
        background: rgba(15, 15, 15, 0.8);
        border-top: 1px solid rgba(212, 175, 55, 0.3);
    }

    /* CRITICAL: Hide ALL buttons in gallery/card sections */
    .centered-gallery button,
    .centered-gallery [data-testid="stButton"],
    .featured-section button,
    .featured-section [data-testid="stButton"],
    button[data-testid*="avail"],
    button[data-testid*="new"],
    button[data-testid*="browse"],
    button[data-testid*="feat"],
    [data-testid="column"] button {
        display: none !important;
        visibility: hidden !important;
        height: 0 !important;
        width: 0 !important;
        margin: 0 !important;
        padding: 0 !important;
        position: absolute !important;
        left: -9999px !important;
        opacity: 0 !important;
    }

    /* Make clickable cards trigger their buttons */
    .clickable-card {
        cursor: pointer;
    }

    .footer-disclaimer {
        max-width: 900px;
        margin: 0 auto 2rem auto;
        padding: 2rem;
        background: rgba(25, 25, 25, 0.6);
        border: 1px solid rgba(212, 175, 55, 0.3);
        border-left: 3px solid #d4af37;
    }

    .footer-title {
        font-family: 'Cinzel', serif;
        font-size: 1.5rem;
        color: #f5f5f5;
        text-align: center;
        margin-bottom: 1rem;
        letter-spacing: 0.1em;
    }

    .footer-subtitle {
        font-family: 'Lora', serif;
        font-size: 1rem;
        color: #d4d4d4;
        text-align: center;
        margin-bottom: 1.5rem;
        font-style: italic;
    }

    .footer-text {
        font-family: 'Lora', serif;
        font-size: 0.95rem;
        color: #c4c4c4;
        line-height: 1.8;
        margin-bottom: 1rem;
    }

    .footer-text a {
        color: #d4af37;
        text-decoration: none;
        border-bottom: 1px solid transparent;
        transition: border-color 0.3s ease;
    }

    .footer-text a:hover {
        border-bottom-color: #d4af37;
    }

    .footer-notice {
        font-family: 'Lora', serif;
        font-size: 0.9rem;
        color: #c4c4c4;
        text-align: center;
        margin-top: 2rem;
        padding-top: 1.5rem;
        border-top: 1px solid rgba(212, 175, 55, 0.2);
    }

    .footer-copyright {
        font-family: 'Cinzel', serif;
        font-size: 0.8rem;
        color: #a89968;
        text-align: center;
        margin-top: 1.5rem;
        letter-spacing: 0.15em;
    }

    @media (max-width: 768px) {
        .footer-disclaimer {
            padding: 1.5rem;
        }
        .footer-title {
            font-size: 1.2rem;
        }
        .footer-text {
            font-size: 0.85rem;
        }
    }
    </style>
""", unsafe_allow_html=True)

def get_next_id():
    if not models_data:
        return 1
    return max(m['id'] for m in models_data) + 1

def add_model(model_data):
    model_data['id'] = get_next_id()
    if 'featured' not in model_data:
        model_data['featured'] = 'none'
    if 'date_added' not in model_data:
        model_data['date_added'] = datetime.now().strftime('%Y-%m-%d')
    models_data.append(model_data)
    save_database({'models': models_data})
    st.success(f"✨ {model_data['name']} added successfully!")

def update_model(model_id, updated_data):
    for i, model in enumerate(models_data):
        if model['id'] == model_id:
            models_data[i].update(updated_data)
            save_database({'models': models_data})
            st.success("✨ Model updated successfully!")
            return

def delete_model(model_id):
    global models_data
    models_data = [m for m in models_data if m['id'] != model_id]
    save_database({'models': models_data})
    st.success("✨ Model deleted successfully!")

def display_media(url, width='stretch'):
    """Display either image or video based on URL"""
    video_extensions = ['.mp4', '.webm', '.mov', '.avi', '.mkv', '.m4v']
    if any(url.lower().endswith(ext) for ext in video_extensions):
        st.video(url)
    else:
        # For st.image, use 'auto' to fill container or specific width in pixels
        st.image(url)

def show_footer():
    """Display footer with disclaimer and legal information"""
    # Use st.write with markdown to avoid escaping
    st.markdown("---")
    st.markdown("")
    st.markdown("")
    
    # Title
    st.markdown("<h2 style='text-align: center; font-family: Cinzel, serif; color: #f5f5f5; font-size: 1.5rem; letter-spacing: 0.1em;'>YOU'RE IN SAFE HANDS</h2>", unsafe_allow_html=True)
    st.markdown("<p style='text-align: center; font-family: Lora, serif; color: #d4d4d4; font-style: italic; margin-bottom: 2rem;'>House of Hathor follows all industry rules and regulations.</p>", unsafe_allow_html=True)
    
    # Disclaimer text
    disclaimer_text = """
    **DISCLAIMER** - The engagement of a companion through House of Hathor directory is an agreement 
    to an allotted amount of time in exchange for compensation. Aside from this predetermined amount of time, 
    no specific activities are suggested or promised. House of Hathor does not control, endorse or approve of 
    any of the advertisers on the site. By engaging with companions on the House of Hathor directory, you 
    agree that you understand the nature of companionship services. You are not purchasing the right to have 
    any tasks performed or the right to perform any tasks. House of Hathor makes no promises or representations 
    about the person you contact or engage with. It is your responsibility to act within the law. House of Hathor 
    requires everyone that signs up for an advertisement on our page to undergo a third-party age and identity 
    verification, but no guarantee is made related to identity or age. You must do your own due diligence to 
    ensure you are not in violation of any state or local laws.
    """
    
    st.markdown(f"<div style='max-width: 900px; margin: 0 auto; padding: 2rem; background: rgba(25, 25, 25, 0.6); border: 1px solid rgba(212, 175, 55, 0.3); border-left: 3px solid #d4af37;'><p style='font-family: Lora, serif; font-size: 0.95rem; color: #c4c4c4; line-height: 1.8;'>{disclaimer_text}</p></div>", unsafe_allow_html=True)
    
    st.markdown("")
    
    # Notice
    st.markdown("<p style='text-align: center; font-family: Lora, serif; font-size: 0.9rem; color: #c4c4c4; margin-top: 2rem; padding-top: 1.5rem; border-top: 1px solid rgba(212, 175, 55, 0.2);'>House of Hathor has a Zero Tolerance policy toward Human Trafficking and Underage Providers.<br><strong>If you suspect Human Trafficking, immediately contact appropriate authorities.</strong></p>", unsafe_allow_html=True)
    
    st.markdown("")
    
    # Copyright
    st.markdown("<p style='text-align: center; font-family: Cinzel, serif; font-size: 0.8rem; color: #a89968; margin-top: 1.5rem; letter-spacing: 0.15em;'>© 2026 HOUSE OF HATHOR · ALL RIGHTS RESERVED · PREMIUM COMPANIONSHIP SERVICES</p>", unsafe_allow_html=True)
    
    st.markdown("")
    st.markdown("")

def show_navigation():
    # Only show admin button if already logged in
    if st.session_state.admin_logged_in:
        col1, col2, col3 = st.columns([1, 1, 4])
        with col1:
            if st.button("ADMIN", width='stretch'):
                st.session_state.page = 'admin'
                st.session_state.selected_model_id = None
                st.rerun()
        with col2:
            if st.button("LOGOUT", width='stretch'):
                st.session_state.admin_logged_in = False
                st.session_state.page = 'home'
                st.rerun()
    else:
        # Show browse button for regular users
        if st.session_state.page == 'home':
            col1, col2, col3 = st.columns([5, 1, 1])
            with col3:
                if st.button("BROWSE ALL", use_container_width=True):
                    st.session_state.page = 'browse'
                    st.rerun()
        elif st.session_state.page == 'browse':
            if st.button("← HOME"):
                st.session_state.page = 'home'
                st.rerun()
        elif st.session_state.page == 'profile':
            col1, col2 = st.columns([5, 1])
            with col1:
                if st.button("← HOME"):
                    st.session_state.page = 'home'
                    st.session_state.selected_model_id = None
                    st.rerun()
            with col2:
                if st.button("BROWSE ALL", use_container_width=True):
                    st.session_state.page = 'browse'
                    st.rerun()

def show_welcome_page():
    """Elegant welcome/landing page"""
    # Use absolute positioning to force to top
    st.markdown('''
        <style>
        /* Nuclear option - absolute positioning */
        .block-container {
            padding: 0 !important;
            margin: 0 !important;
            max-width: 100% !important;
        }
        .main {
            padding: 0 !important;
            margin: 0 !important;
        }
        .main > div {
            padding: 0 !important;
            margin: 0 !important;
        }
        header {
            display: none !important;
        }
        [data-testid="stVerticalBlock"] {
            padding: 0 !important;
            margin: 0 !important;
        }
        /* Absolute position the welcome page */
        .welcome-page-absolute {
            position: absolute;
            top: 0;
            left: 0;
            right: 0;
            width: 100%;
            padding-top: 3rem;
            z-index: 100;
        }
        </style>
    ''', unsafe_allow_html=True)

    st.markdown('<div class="welcome-page welcome-page-absolute">', unsafe_allow_html=True)

    # Display logo - centered
    logo_base64 = get_base64_image(LOGO_PATH)
    if logo_base64:
        st.markdown(f'''
            <div class="welcome-logo" style="text-align: center; width: 100%; margin-top: 0;">
                <img src="data:image/png;base64,{logo_base64}"
                     style="max-width:500px; width: 100%; height: auto; filter:drop-shadow(0 15px 40px rgba(212, 175, 55, 0.5)); transform: scale(1.3); transform-origin: center;">
            </div>
        ''', unsafe_allow_html=True)
    else:
        st.markdown('<div class="luxury-title" style="animation: fadeInScale 2s ease-out; font-size: 4rem;">𓁐 HOUSE OF HATHOR 𓁐</div>', unsafe_allow_html=True)

    # Catchline
    st.markdown('''
        <div class="welcome-catchline" style="text-align: center; width: 100%;">
            Where Elegance Meets Distinction
        </div>
    ''', unsafe_allow_html=True)

    # Divider - with proper styling
    st.markdown('''
        <div style="text-align: center; margin: 0.8rem auto; width: 100%;">
            <div style="display: inline-block; position: relative; width: 250px; height: 1px; background: linear-gradient(90deg, transparent, #d4af37, transparent);">
                <span style="position: absolute; top: -10px; left: -12px; color: #d4af37; font-size: 0.7rem;">◆</span>
                <span style="position: absolute; top: -10px; right: -12px; color: #d4af37; font-size: 0.7rem;">◆</span>
            </div>
        </div>
    ''', unsafe_allow_html=True)

    # Tagline
    st.markdown('''
        <div class="welcome-tagline" style="text-align: center; width: 100%;">
            Curated Excellence · Absolute Discretion
        </div>
    ''', unsafe_allow_html=True)

    # Enter button - centered
    st.markdown('<div class="welcome-enter-btn" style="padding-bottom: 3rem;">', unsafe_allow_html=True)
    col1, col2, col3 = st.columns([2, 1, 2])
    with col2:
        if st.button("Enter", width='stretch'):
            st.session_state.show_welcome = False
            st.rerun()
    st.markdown('</div>', unsafe_allow_html=True)

    st.markdown('</div>', unsafe_allow_html=True)

def show_admin_page():
    st.markdown('<div class="luxury-title">Admin Panel</div>', unsafe_allow_html=True)

    if not st.session_state.admin_logged_in:
        st.markdown('<div class="luxury-subtitle">Secure Access Required</div>', unsafe_allow_html=True)
        password = st.text_input("Password", type="password")
        if st.button("LOGIN"):
            if password == ADMIN_PASSWORD:
                st.session_state.admin_logged_in = True
                st.rerun()
            else:
                st.error("❌ Access Denied")
        return

    tab1, tab2, tab3, tab4 = st.tabs(["📋 Manage Models", "➕ Add New Model", "📞 Contact Settings", "⚙️ Settings"])

    with tab1:
        st.markdown("### Current Models")
        if not models_data:
            st.info("No models yet.")
        else:
            for model in models_data:
                with st.expander(f"{model['name']} - {model['availability']}"):
                    col1, col2 = st.columns([1, 2])
                    with col1:
                        display_media(model['mainImage'], width=200)
                    with col2:
                        new_name = st.text_input("Name", model['name'], key=f"n{model['id']}")
                        new_avail = st.selectbox("Availability", ["Available", "Not Available"],
                            index=0 if model['availability']=="Available" else 1, key=f"a{model['id']}")
                        new_featured = st.selectbox("Featured", ["none", "new", "top"],
                            index=["none", "new", "top"].index(model.get('featured', 'none')), key=f"f{model['id']}")
                        new_loc = st.text_input("Location", model['location'], key=f"l{model['id']}")
                        new_age = st.number_input("Age", value=model['age'], min_value=18, key=f"ag{model['id']}")
                        new_height = st.text_input("Height", model['height'], key=f"h{model['id']}")
                        new_meas = st.text_input("Measurements", model['measurements'], key=f"m{model['id']}")
                        new_spec = st.text_input("Specialty", model['specialty'], key=f"s{model['id']}")
                        new_bio = st.text_area("Bio", model['bio'], key=f"b{model['id']}")
                        new_rating = st.number_input("Rating", value=model['rating'], min_value=0.0,
                            max_value=5.0, step=0.1, key=f"r{model['id']}")
                        new_img = st.text_input("Main Image/Video URL", model['mainImage'], key=f"i{model['id']}")
                        new_gallery = st.text_area("Gallery (one per line)",
                            "\n".join(model['gallery']), key=f"g{model['id']}")
                        
                        st.markdown("**Videos**")
                        st.caption("Add Cloudinary video URLs - supports two formats:")
                        st.caption("Simple: Just paste video URLs (one per line)")
                        st.caption("Advanced: title|url|duration (e.g., Introduction|https://...|0:45)")
                        
                        # Get existing videos
                        existing_videos = model.get('videos', [])
                        if existing_videos:
                            # Convert to text format for editing
                            video_text_lines = []
                            for video in existing_videos:
                                if isinstance(video, dict):
                                    # Advanced format with metadata
                                    title = video.get('title', 'Video')
                                    url = video.get('url', '')
                                    duration = video.get('duration', '')
                                    video_text_lines.append(f"{title}|{url}|{duration}")
                                else:
                                    # Simple URL format
                                    video_text_lines.append(video)
                            video_text = "\n".join(video_text_lines)
                        else:
                            video_text = ""
                        
                        new_videos = st.text_area(
                            "Videos (one per line)",
                            video_text,
                            key=f"v{model['id']}",
                            height=150,
                            help="Paste Cloudinary video URLs. Format: 'Title|URL|Duration' or just 'URL'"
                        )
                        
                        st.markdown("**Services & Specialties**")
                        st.caption("Select all services offered")
                        
                        # Define all available services
                        all_services = [
                            # Location
                            "Incall", "Outcall", "Outcall Service",
                            # Categories
                            "Female Escorts", "Male Escorts", "Agency Escorts", "VIP Escorts", 
                            "Elite Escorts", "High Class Escorts", "Call Girls",
                            # Appearance
                            "Latina Escorts", "Brunette Escorts", "Busty Escorts",
                            # Service Types
                            "Anal", "AWO", "BBBJ", "BBW", "BDSM/Bondage", "BFE", "Bisexual",
                            "Body to Body", "CBJ", "CIM", "COF", "Couples", "DP",
                            "Extra Balls", "Foot Fetish", "Full Service", "Gang Bang",
                            "GFE", "Golden Shower", "HJ",
                            # Experiences  
                            "Kissing", "Masturbation", "Massage", "Oral with no Condom",
                            "Oral With Protection", "OWO", "Party Companion", "Event Companion",
                            "Pole Play", "PSE", "Roleplay", "Squirting", "Striptease",
                            "SWO", "Tantric Massage", "YMMV",
                            # Travel & Dates
                            "Dinner Dates", "Travel Companion", "Overnight", "Weekend Getaways",
                            # Additional
                            "Fetish Friendly", "Domination"
                        ]
                        
                        # Get current services
                        current_services = model.get('services', [])
                        
                        # Multiselect for services
                        new_services = st.multiselect(
                            "Services Offered",
                            options=all_services,
                            default=current_services,
                            key=f"serv{model['id']}"
                        )
                        
                        new_ig = st.text_input("Instagram", model['instagram'], key=f"ig{model['id']}")
                        new_tw = st.text_input("Twitter", model['twitter'], key=f"tw{model['id']}")

                        st.markdown("**Physical Information**")
                        phys = model.get('physical_info', {})
                        new_ethnicity = st.text_input("Ethnicity", phys.get('ethnicity', ''), key=f"eth{model['id']}")
                        new_weight = st.text_input("Weight (lbs)", phys.get('weight', ''), key=f"wt{model['id']}")
                        new_hair_color = st.text_input("Hair Color", phys.get('hair_color', ''), key=f"hc{model['id']}")
                        new_hair_length = st.selectbox("Hair Length", ["Short", "Medium", "Long"],
                            index=["Short", "Medium", "Long"].index(phys.get('hair_length', 'Long')), key=f"hl{model['id']}")
                        new_hair_style = st.text_input("Hair Style", phys.get('hair_style', ''), key=f"hs{model['id']}")
                        new_eye_color = st.text_input("Eye Color", phys.get('eye_color', ''), key=f"ec{model['id']}")
                        new_smokes = st.selectbox("Smokes", ["No", "Occasionally", "Yes"],
                            index=["No", "Occasionally", "Yes"].index(phys.get('smokes', 'No')), key=f"sm{model['id']}")
                        new_tattoos = st.selectbox("Tattoos", ["No", "Small", "Medium", "Large"],
                            index=["No", "Small", "Medium", "Large"].index(phys.get('tattoos', 'No')), key=f"tt{model['id']}")
                        new_piercings = st.text_input("Piercings", phys.get('piercings', ''), key=f"pc{model['id']}")
                        new_breast_implants = st.selectbox("Breast Implants", ["No", "Yes"],
                            index=["No", "Yes"].index(phys.get('breast_implants', 'No')), key=f"bi{model['id']}")
                        new_breast_size = st.text_input("Breast Size", phys.get('breast_size', ''), key=f"bs{model['id']}")
                        new_orientation = st.selectbox("Orientation", ["Straight", "Bisexual", "Lesbian", "Other"],
                            index=["Straight", "Bisexual", "Lesbian", "Other"].index(phys.get('orientation', 'Straight')), key=f"or{model['id']}")

                        st.markdown("**Rates**")
                        rates = model.get('rates', {})
                        new_rate_30m = st.text_input("30 Minutes", rates.get('30_min', ''), key=f"r30m{model['id']}")
                        new_rate_1h = st.text_input("1 Hour", rates.get('1_hour', ''), key=f"r1h{model['id']}")
                        new_rate_2h = st.text_input("2 Hours", rates.get('2_hours', ''), key=f"r2h{model['id']}")
                        new_rate_3h = st.text_input("3 Hours", rates.get('3_hours', ''), key=f"r3h{model['id']}")
                        new_rate_on = st.text_input("Overnight", rates.get('overnight', ''), key=f"ron{model['id']}")
                        new_rate_we = st.text_input("Weekend", rates.get('weekend', ''), key=f"rwe{model['id']}")

                        st.markdown("**Reviews (Admin Only)**")
                        reviews = model.get('reviews', [])
                        for ridx, review in enumerate(reviews):
                            st.text_area(f"Review {ridx+1}", review.get('text', ''), key=f"rev{model['id']}_{ridx}", disabled=True)
                            st.caption(f"Date: {review.get('date', 'N/A')}")
                            if st.button(f"Delete Review {ridx+1}", key=f"delrev{model['id']}_{ridx}"):
                                reviews.pop(ridx)
                                update_model(model['id'], {'reviews': reviews})
                                st.rerun()

                        new_review = st.text_area("Add New Review", key=f"newrev{model['id']}")
                        if st.button("Add Review", key=f"addrev{model['id']}"):
                            if new_review:
                                if 'reviews' not in model:
                                    model['reviews'] = []
                                model['reviews'].append({
                                    'text': new_review,
                                    'date': datetime.now().strftime('%Y-%m-%d %H:%M')
                                })
                                update_model(model['id'], {'reviews': model['reviews']})
                                st.rerun()

                        c1, c2 = st.columns(2)
                        with c1:
                            if st.button("💾 SAVE", key=f"save{model['id']}"):
                                # Process videos
                                processed_videos = []
                                if new_videos.strip():
                                    for line in new_videos.split('\n'):
                                        line = line.strip()
                                        if not line:
                                            continue
                                        
                                        # Check if it's advanced format (title|url|duration)
                                        if '|' in line:
                                            parts = [p.strip() for p in line.split('|')]
                                            if len(parts) >= 2:
                                                video_obj = {
                                                    'title': parts[0],
                                                    'url': parts[1]
                                                }
                                                if len(parts) >= 3 and parts[2]:
                                                    video_obj['duration'] = parts[2]
                                                # Auto-generate thumbnail
                                                if parts[1].endswith('.mp4'):
                                                    video_obj['thumbnail'] = parts[1].replace('.mp4', '.jpg')
                                                processed_videos.append(video_obj)
                                        else:
                                            # Simple URL format
                                            processed_videos.append(line)
                                
                                updated = {
                                    'name': new_name, 'availability': new_avail, 'location': new_loc,
                                    'age': new_age, 'height': new_height, 'measurements': new_meas,
                                    'specialty': new_spec, 'bio': new_bio, 'rating': new_rating,
                                    'mainImage': new_img, 'featured': new_featured,
                                    'date_added': model.get('date_added', datetime.now().strftime('%Y-%m-%d')),
                                    'gallery': [u.strip() for u in new_gallery.split('\n') if u.strip()],
                                    'videos': processed_videos,
                                    'services': new_services,
                                    'instagram': new_ig, 'twitter': new_tw,
                                    'physical_info': {
                                        'ethnicity': new_ethnicity,
                                        'sex': model.get('physical_info', {}).get('sex', 'Female'),
                                        'weight': new_weight,
                                        'hair_color': new_hair_color,
                                        'hair_length': new_hair_length,
                                        'hair_style': new_hair_style,
                                        'eye_color': new_eye_color,
                                        'smokes': new_smokes,
                                        'tattoos': new_tattoos,
                                        'piercings': new_piercings,
                                        'breast_implants': new_breast_implants,
                                        'breast_size': new_breast_size,
                                        'orientation': new_orientation
                                    },
                                    'rates': {
                                        '30_min': new_rate_30m,
                                        '1_hour': new_rate_1h,
                                        '2_hours': new_rate_2h,
                                        '3_hours': new_rate_3h,
                                        'overnight': new_rate_on,
                                        'weekend': new_rate_we
                                    },
                                    'reviews': model.get('reviews', [])
                                }
                                update_model(model['id'], updated)
                                st.rerun()
                        with c2:
                            if st.button("🗑️ DELETE", key=f"del{model['id']}"):
                                delete_model(model['id'])
                                st.rerun()

    with tab2:
        st.markdown("### Add New Model")
        with st.form("add_form"):
            name = st.text_input("Name *")
            availability = st.selectbox("Availability", ["Available", "Not Available"])
            featured = st.selectbox("Featured Section", ["none", "new", "top"])
            location = st.text_input("Location *")
            age = st.number_input("Age", min_value=18, value=25)
            height = st.text_input("Height", value="5'8\"")
            measurements = st.text_input("Measurements", value="34-24-36")
            specialty = st.text_input("Specialty", value="Fashion & Editorial")
            bio = st.text_area("Bio")
            rating = st.number_input("Rating", min_value=0.0, max_value=5.0, value=5.0, step=0.1)
            main_image = st.text_input("Main Image/Video URL *")
            gallery_urls = st.text_area("Gallery URLs (one per line)")
            
            st.markdown("**Videos (Optional)**")
            st.caption("Paste Cloudinary video URLs - one per line")
            st.caption("Simple: Just URL  OR  Advanced: Title|URL|Duration")
            video_urls = st.text_area(
                "Video URLs (one per line)",
                help="Example: Introduction|https://res.cloudinary.com/.../intro.mp4|0:45"
            )
            
            st.markdown("**Services & Specialties**")
            st.caption("Select all services offered")
            
            # Define all available services
            all_services = [
                # Location
                "Incall", "Outcall", "Outcall Service",
                # Categories
                "Female Escorts", "Male Escorts", "Agency Escorts", "VIP Escorts", 
                "Elite Escorts", "High Class Escorts", "Call Girls",
                # Appearance
                "Latina Escorts", "Brunette Escorts", "Busty Escorts",
                # Service Types
                "Anal", "AWO", "BBBJ", "BBW", "BDSM/Bondage", "BFE", "Bisexual",
                "Body to Body", "CBJ", "CIM", "COF", "Couples", "DP",
                "Extra Balls", "Foot Fetish", "Full Service", "Gang Bang",
                "GFE", "Golden Shower", "HJ",
                # Experiences  
                "Kissing", "Masturbation", "Massage", "Oral with no Condom",
                "Oral With Protection", "OWO", "Party Companion", "Event Companion",
                "Pole Play", "PSE", "Roleplay", "Squirting", "Striptease",
                "SWO", "Tantric Massage", "YMMV",
                # Travel & Dates
                "Dinner Dates", "Travel Companion", "Overnight", "Weekend Getaways",
                # Additional
                "Fetish Friendly", "Domination"
            ]
            
            services = st.multiselect(
                "Services Offered",
                options=all_services,
                default=[]
            )
            
            instagram = st.text_input("Instagram", value="@username")
            twitter = st.text_input("Twitter", value="@username")

            st.markdown("**Physical Information**")
            ethnicity = st.text_input("Ethnicity")
            sex = st.selectbox("Sex", ["Female", "Male", "Other"])
            weight = st.text_input("Weight (lbs)")
            hair_color = st.text_input("Hair Color")
            hair_length = st.selectbox("Hair Length", ["Short", "Medium", "Long"])
            hair_style = st.text_input("Hair Style")
            eye_color = st.text_input("Eye Color")
            smokes = st.selectbox("Smokes", ["No", "Occasionally", "Yes"])
            tattoos = st.selectbox("Tattoos", ["No", "Small", "Medium", "Large"])
            piercings = st.text_input("Piercings")
            breast_implants = st.selectbox("Breast Implants", ["No", "Yes"])
            breast_size = st.text_input("Breast Size")
            orientation = st.selectbox("Orientation", ["Straight", "Bisexual", "Lesbian", "Gay", "Other"])

            st.markdown("**Rates**")
            rate_30m = st.text_input("30 Minutes (e.g., $300)")
            rate_1h = st.text_input("1 Hour (e.g., $500)")
            rate_2h = st.text_input("2 Hours (e.g., $900)")
            rate_3h = st.text_input("3 Hours (e.g., $1,200)")
            rate_on = st.text_input("Overnight (e.g., $2,500)")
            rate_we = st.text_input("Weekend (e.g., $5,000)")

            if st.form_submit_button("✨ ADD MODEL"):
                if name and location and main_image:
                    # Process videos
                    processed_videos = []
                    if video_urls.strip():
                        for line in video_urls.split('\n'):
                            line = line.strip()
                            if not line:
                                continue
                            
                            # Check if it's advanced format (title|url|duration)
                            if '|' in line:
                                parts = [p.strip() for p in line.split('|')]
                                if len(parts) >= 2:
                                    video_obj = {
                                        'title': parts[0],
                                        'url': parts[1]
                                    }
                                    if len(parts) >= 3 and parts[2]:
                                        video_obj['duration'] = parts[2]
                                    # Auto-generate thumbnail
                                    if parts[1].endswith('.mp4'):
                                        video_obj['thumbnail'] = parts[1].replace('.mp4', '.jpg')
                                    processed_videos.append(video_obj)
                            else:
                                # Simple URL format
                                processed_videos.append(line)
                    
                    new_model = {
                        'name': name, 'availability': availability, 'location': location,
                        'age': age, 'height': height, 'measurements': measurements,
                        'specialty': specialty, 'bio': bio, 'rating': rating,
                        'mainImage': main_image, 'featured': featured,
                        'gallery': [u.strip() for u in gallery_urls.split('\n') if u.strip()],
                        'videos': processed_videos,
                        'services': services,
                        'instagram': instagram, 'twitter': twitter,
                        'physical_info': {
                            'ethnicity': ethnicity, 'sex': sex, 'weight': weight,
                            'hair_color': hair_color, 'hair_length': hair_length,
                            'hair_style': hair_style, 'eye_color': eye_color,
                            'smokes': smokes, 'tattoos': tattoos, 'piercings': piercings,
                            'breast_implants': breast_implants, 'breast_size': breast_size,
                            'orientation': orientation
                        },
                        'rates': {
                            '30_min': rate_30m,
                            '1_hour': rate_1h,
                            '2_hours': rate_2h,
                            '3_hours': rate_3h,
                            'overnight': rate_on,
                            'weekend': rate_we
                        },
                        'reviews': []
                    }
                    add_model(new_model)
                    st.rerun()
                else:
                    st.error("Please fill in all required fields (*)")

    with tab3:
        st.markdown("### Contact Information")
        st.markdown("This information will be shown in the booking modal when clients click 'Inquire About Availability'")

        with st.form("contact_form"):
            st.markdown("**Phone Number**")
            new_phone = st.text_input("Display Format (e.g., +1 (234) 567-8900)",
                value=contact_info.get('phone', ''),
                help="This is how the phone number will appear to clients")

            st.markdown("**Telegram**")
            new_telegram = st.text_input("Telegram Username (without @)",
                value=contact_info.get('telegram', ''),
                help="Just the username, e.g., 'yourusername'")

            if st.form_submit_button("💾 Save Contact Information"):
                db['contact_info'] = {
                    'phone': new_phone,
                    'telegram': new_telegram
                }
                save_database(db)
                st.success("✨ Contact information updated successfully!")
                st.rerun()

    with tab4:
        st.info(f"📊 Total Models: {len(models_data)}")
        st.info(f"✨ Available: {len([m for m in models_data if m['availability']=='Available'])}")
        st.info(f"⭐ Top Models: {len([m for m in models_data if m.get('featured')=='top'])}")
        st.info(f"🆕 New Models: {len([m for m in models_data if m.get('featured')=='new'])}")

def show_home_page():
    # Force scroll to top when entering home page
    st.markdown("""
        <script>
        window.parent.document.querySelector('section.main').scrollTo(0, 0);
        </script>
    """, unsafe_allow_html=True)

    # Add back-to-top button
    st.markdown("""
        <div class="back-to-top" id="backToTop" onclick="scrollToTop()"></div>

        <script>
        // Back to Top functionality
        function scrollToTop() {
            window.parent.document.querySelector('section.main').scrollTo({
                top: 0,
                behavior: 'smooth'
            });
        }

        // Show/hide back to top button on scroll
        const mainSection = window.parent.document.querySelector('section.main');
        if (mainSection) {
            mainSection.addEventListener('scroll', function() {
                const backToTop = document.getElementById('backToTop');
                if (backToTop) {
                    if (mainSection.scrollTop > 300) {
                        backToTop.classList.add('visible');
                    } else {
                        backToTop.classList.remove('visible');
                    }
                }
            });
        }
        </script>
    """, unsafe_allow_html=True)

    # Lightbox for images
    st.markdown("""
        <div class="lightbox" id="lightbox" onclick="closeLightbox()">
            <span class="lightbox-close">&times;</span>
            <img class="lightbox-content" id="lightboxImg">
        </div>

        <script>
        function openLightbox(src) {
            const lightbox = document.getElementById('lightbox');
            const lightboxImg = document.getElementById('lightboxImg');
            lightbox.classList.add('active');
            lightboxImg.src = src;
        }

        function closeLightbox() {
            const lightbox = document.getElementById('lightbox');
            lightbox.classList.remove('active');
        }

        // Add click handlers to all gallery images
        setTimeout(function() {
            const images = window.parent.document.querySelectorAll('[data-testid="stImage"] img');
            images.forEach(img => {
                if (!img.classList.contains('lightbox-enabled')) {
                    img.classList.add('lightbox-enabled');
                    img.style.cursor = 'pointer';
                    img.onclick = function(e) {
                        e.stopPropagation();
                        openLightbox(this.src);
                    };
                }
            });
        }, 1000);
        </script>
    """, unsafe_allow_html=True)

    # Display logo with elegant styling
    logo_base64 = get_base64_image(LOGO_PATH)
    if logo_base64:
        st.markdown(f'<div style="text-align:center;margin:3rem 0 2rem 0;"><img src="data:image/png;base64,{logo_base64}" style="max-width:500px;filter:drop-shadow(0 10px 40px rgba(212, 175, 55, 0.4)); transform: scale(1.3); transform-origin: center;"></div>', unsafe_allow_html=True)
    else:
        # Fallback if logo file not found
        st.markdown('<div class="luxury-title">ELITE MODELS</div>', unsafe_allow_html=True)
        st.markdown('<div class="luxury-subtitle">Luxury Companion Directory</div>', unsafe_allow_html=True)

    # Welcome Section - centered and refined
    st.markdown("""
        <div class="welcome-section">
            <h1 class="welcome-heading">Distinguished Clientele</h1>
            <p class="welcome-text">
                You have arrived at the pinnacle of elegance. Our carefully curated collection
                represents the epitome of sophistication and refinement. Each companion has been
                selected with meticulous attention to grace, intelligence, and timeless beauty.
                We cater exclusively to discerning individuals who appreciate the finest experiences
                life has to offer.
            </p>
        </div>
    """, unsafe_allow_html=True)

    st.markdown('<div class="luxury-divider"></div>', unsafe_allow_html=True)

    # Featured Selection - Clean 3-column layout
    featured_models = [m for m in models_data if m.get('featured') == 'top']
    if featured_models:
        st.markdown('<div class="section-header">Featured Selection</div>', unsafe_allow_html=True)
        st.markdown('<div class="section-subtitle">Our most distinguished companions</div>', unsafe_allow_html=True)

        # 3 columns for cleaner look
        col1, col2, col3 = st.columns(3)
        cols = [col1, col2, col3]
        
        for idx, model in enumerate(featured_models[:3]):
            with cols[idx]:
                badge_class = "available-badge" if model['availability'] == "Available" else "booked-badge"
                badge_text = "AVAILABLE" if model['availability'] == "Available" else "ENGAGED"
                
                # Card with image
                st.markdown(f'''
                    <div class="model-card">
                        <div class="model-card-image">
                            <span class="{badge_class}">{badge_text}</span>
                            <img src="{model['mainImage']}" style="width: 100%; height: 400px; object-fit: cover; display: block;">
                        </div>
                        <div style="padding: 1rem;">
                            <div class="model-name">{model["name"]}</div>
                            <div style="font-family: 'Cinzel', serif; font-size: 0.8rem; color: #d4af37; text-transform: uppercase; letter-spacing: 0.15em; margin: 0.5rem 0;">{model["specialty"]}</div>
                            <div class="model-info">★ {model["rating"]}/5.0</div>
                        </div>
                    </div>
                ''', unsafe_allow_html=True)

                # Button below
                if st.button("VIEW PROFILE", key=f"feat{model['id']}", use_container_width=True):
                    st.session_state.selected_model_id = model['id']
                    st.session_state.page = 'profile'
                    st.rerun()

    st.markdown('<div class="luxury-divider"></div>', unsafe_allow_html=True)

    # Search and Filters - centered
    st.markdown('<div class="centered-gallery">', unsafe_allow_html=True)
    col1, col2, col3 = st.columns([2, 1, 1])
    with col1:
        search_query = st.text_input("Search by name, location, or specialty", "", placeholder="Search our collection...")
    with col2:
        filt_avail = st.selectbox("Status", ["All", "Available"])
    with col3:
        locs = ["All Locations"] + sorted(list(set(m['location'] for m in models_data)))
        filt_loc = st.selectbox("Location", locs)
    st.markdown('</div>', unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # Filter models based on search and filters
    def matches_search(model, query):
        if not query:
            return True
        query = query.lower()
        return (query in model['name'].lower() or
                query in model['location'].lower() or
                query in model['specialty'].lower())

    filtered = [m for m in models_data
        if matches_search(m, search_query)
        and (filt_avail=="All" or m['availability']==filt_avail)
        and (filt_loc=="All Locations" or m['location']==filt_loc)]

    # All Available Models Section - CENTERED
    available_models = [m for m in filtered if m['availability'] == 'Available']
    if available_models:
        st.markdown('<div class="section-header">Available Now</div>', unsafe_allow_html=True)
        st.markdown('<div class="section-subtitle">Ready for engagement</div>', unsafe_allow_html=True)

        st.markdown('<div class="centered-gallery">', unsafe_allow_html=True)
        cols = st.columns(4)
        for idx, model in enumerate(available_models):
            with cols[idx % 4]:
                # Card with image
                st.markdown(f'''
                    <div class="model-card">
                        <div class="model-card-image">
                            <span class="available-badge">AVAILABLE</span>
                            <img src="{model['mainImage']}" style="width: 100%; height: 350px; object-fit: cover; display: block;">
                        </div>
                        <div style="padding: 1rem;">
                            <div class="model-name">{model["name"]}</div>
                            <div class="model-location">{model["location"]}</div>
                            <div class="model-info">★ {model["rating"]} · {model["age"]} years</div>
                        </div>
                    </div>
                ''', unsafe_allow_html=True)

                # Button below card
                if st.button("VIEW PROFILE", key=f"avail{model['id']}", use_container_width=True):
                    st.session_state.selected_model_id = model['id']
                    st.session_state.page = 'profile'
                    st.rerun()

                st.markdown("<br>", unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)

        st.markdown('<div class="luxury-divider"></div>', unsafe_allow_html=True)

    # New Models Section - CENTERED
    new_models = [m for m in filtered if m.get('featured') == 'new']
    if new_models:
        st.markdown('<div class="section-header">New Arrivals</div>', unsafe_allow_html=True)
        st.markdown('<div class="section-subtitle">Recently joined our collection</div>', unsafe_allow_html=True)

        st.markdown('<div class="centered-gallery">', unsafe_allow_html=True)
        cols = st.columns(4)
        for idx, model in enumerate(new_models[:8]):
            with cols[idx % 4]:
                badge_class = "available-badge" if model['availability']=="Available" else "booked-badge"
                badge_text = "AVAILABLE" if model['availability']=="Available" else "ENGAGED"

                st.markdown(f'''
                    <div class="model-card">
                        <div class="model-card-image">
                            <span class="{badge_class}">{badge_text}</span>
                            <img src="{model['mainImage']}" style="width: 100%; height: 350px; object-fit: cover; display: block;">
                        </div>
                        <div style="padding: 1rem;">
                            <div class="model-name">{model["name"]}</div>
                            <div class="model-info">★ {model["rating"]}</div>
                        </div>
                    </div>
                ''', unsafe_allow_html=True)
                
                # Button below card
                if st.button("VIEW PROFILE", key=f"new{model['id']}", use_container_width=True):
                    st.session_state.selected_model_id = model['id']
                    st.session_state.page = 'profile'
                    st.rerun()
        st.markdown('</div>', unsafe_allow_html=True)

        st.markdown('<div class="luxury-divider"></div>', unsafe_allow_html=True)

    # Recent Reviews Section - CENTERED
    st.markdown('<div class="section-header">Client Testimonials</div>', unsafe_allow_html=True)
    st.markdown('<div class="section-subtitle">Experiences from our distinguished clientele</div>', unsafe_allow_html=True)

    # Collect all reviews from all models
    all_reviews = []
    for model in models_data:
        model_reviews = model.get('reviews', [])
        for review in model_reviews:
            all_reviews.append({
                'model_name': model['name'],
                'model_id': model['id'],
                'text': review.get('text', ''),
                'date': review.get('date', ''),
                'rating': 5
            })

    # Sort by date (newest first) and show top 6
    all_reviews.sort(key=lambda x: x['date'], reverse=True)
    recent_reviews = all_reviews[:6]

    if recent_reviews:
        st.markdown('<div class="centered-gallery">', unsafe_allow_html=True)
        cols = st.columns(2)
        for idx, review in enumerate(recent_reviews):
            with cols[idx % 2]:
                st.markdown(f"""
                    <div class="review-box">
                        <div class="review-rating">★ ★ ★ ★ ★</div>
                        <div class="review-date">{review['date']}</div>
                        <div class="review-text">{review['text'][:200]}{'...' if len(review['text']) > 200 else ''}</div>
                    </div>
                """, unsafe_allow_html=True)
                if st.button("View Profile", key=f"review_{review['model_id']}_{idx}", width='stretch'):
                    st.session_state.selected_model_id = review['model_id']
                    st.rerun()
        st.markdown('</div>', unsafe_allow_html=True)
    else:
        st.info("Client testimonials will appear here.")

    # Footer
    show_footer()

@st.dialog("‎", width="large")  # Using invisible character to hide default title
def show_contact_modal():
    """Display contact options in a modal dialog"""
    # Custom styled title
    st.markdown('''
        <h2 style="font-family: 'Cinzel', serif; font-size: 2.5rem; color: #d4af37; text-align: center; margin: 0 0 0.5rem 0; letter-spacing: 0.15em; font-weight: 600;">BOOK NOW</h2>
    ''', unsafe_allow_html=True)

    st.markdown('<p style="font-family: \'Lora\', serif; font-size: 1rem; color: #c9b896; text-align: center; margin-bottom: 2rem; font-style: italic; letter-spacing: 0.05em;">Choose your preferred method of contact</p>', unsafe_allow_html=True)

    st.markdown('<div style="width: 150px; height: 1px; background: linear-gradient(90deg, transparent, #d4af37, transparent); margin: 1rem auto 2rem auto;"></div>', unsafe_allow_html=True)

    # Phone
    phone_display = contact_info.get('phone', 'Not configured')
    phone_clean = phone_display.replace(' ', '').replace('(', '').replace(')', '').replace('-', '')
    st.markdown(f'''
        <a href="tel:{phone_clean}" style="display: block; padding: 1.5rem 2rem; margin: 1rem 0; background: rgba(25, 25, 25, 0.6); border: 1px solid rgba(212, 175, 55, 0.3); text-decoration: none; color: inherit; border-radius: 4px; transition: all 0.3s ease;">
            <div style="display: flex; align-items: center;">
                <div style="width: 50px; height: 50px; border: 2px solid #d4af37; border-radius: 50%; display: flex; align-items: center; justify-content: center; margin-right: 1.5rem; font-family: 'Cinzel', serif; color: #d4af37; font-size: 0.8rem; font-weight: 600;">P</div>
                <div style="flex: 1;">
                    <div style="font-family: 'Cinzel', serif; font-size: 0.9rem; color: #d4af37; text-transform: uppercase; letter-spacing: 0.15em;">Phone</div>
                    <div style="font-family: 'Lora', serif; font-size: 1.1rem; color: #f5f5f5; margin-top: 0.3rem;">{phone_display}</div>
                </div>
            </div>
        </a>
    ''', unsafe_allow_html=True)

    # Telegram
    telegram_user = contact_info.get('telegram', '')
    st.markdown(f'''
        <a href="https://t.me/{telegram_user}" target="_blank" style="display: block; padding: 1.5rem 2rem; margin: 1rem 0; background: rgba(25, 25, 25, 0.6); border: 1px solid rgba(212, 175, 55, 0.3); text-decoration: none; color: inherit; border-radius: 4px; transition: all 0.3s ease;">
            <div style="display: flex; align-items: center;">
                <div style="width: 50px; height: 50px; border: 2px solid #d4af37; border-radius: 50%; display: flex; align-items: center; justify-content: center; margin-right: 1.5rem; font-family: 'Cinzel', serif; color: #d4af37; font-size: 0.8rem; font-weight: 600;">T</div>
                <div style="flex: 1;">
                    <div style="font-family: 'Cinzel', serif; font-size: 0.9rem; color: #d4af37; text-transform: uppercase; letter-spacing: 0.15em;">Telegram</div>
                    <div style="font-family: 'Lora', serif; font-size: 1.1rem; color: #f5f5f5; margin-top: 0.3rem;">Contact via Telegram</div>
                </div>
            </div>
        </a>
    ''', unsafe_allow_html=True)

def show_browse_page():
    """Browse all companions with search and filtering"""
    # Scroll to top
    st.markdown("""
        <script>
        window.parent.document.querySelector('section.main').scrollTo(0, 0);
        </script>
    """, unsafe_allow_html=True)

    # Logo
    logo_base64 = get_base64_image(LOGO_PATH)
    if logo_base64:
        st.markdown(f'<div style="text-align:center;margin:2rem 0 1rem 0;"><img src="data:image/png;base64,{logo_base64}" style="max-width:350px;filter:drop-shadow(0 10px 40px rgba(212, 175, 55, 0.4)); transform: scale(1.1); transform-origin: center;"></div>', unsafe_allow_html=True)

    st.markdown('<div class="section-header">Browse Collection</div>', unsafe_allow_html=True)
    st.markdown('<div class="section-subtitle">Explore our complete selection</div>', unsafe_allow_html=True)

    # Search and Filters
    st.markdown('<div class="centered-gallery">', unsafe_allow_html=True)
    col1, col2, col3 = st.columns([2, 1, 1])
    with col1:
        search_query = st.text_input("Search by name, location, or specialty", "", placeholder="Search companions...")
    with col2:
        filt_avail = st.selectbox("Status", ["All", "Available", "Not Available"])
    with col3:
        locs = ["All Locations"] + sorted(list(set(m['location'] for m in models_data)))
        filt_loc = st.selectbox("Location", locs)
    st.markdown('</div>', unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # Filter models
    filtered = models_data
    if search_query:
        filtered = [m for m in filtered if
                   search_query.lower() in m['name'].lower() or
                   search_query.lower() in m['location'].lower() or
                   search_query.lower() in m['specialty'].lower()]
    if filt_avail != "All":
        filtered = [m for m in filtered if m['availability'] == filt_avail]
    if filt_loc != "All Locations":
        filtered = [m for m in filtered if m['location'] == filt_loc]

    # Show count
    st.markdown(f'<div style="text-align: center; font-family: \'Lora\', serif; color: #d4d4d4; margin: 1rem 0;">Showing {len(filtered)} companion{"s" if len(filtered) != 1 else ""}</div>', unsafe_allow_html=True)

    # Display all filtered models
    if filtered:
        st.markdown('<div class="centered-gallery">', unsafe_allow_html=True)
        cols = st.columns(4)
        for idx, model in enumerate(filtered):
            with cols[idx % 4]:
                badge_class = "available-badge" if model['availability']=="Available" else "booked-badge"
                badge_text = "AVAILABLE" if model['availability']=="Available" else "ENGAGED"

                st.markdown(f'''
                    <div class="model-card">
                        <div class="model-card-image">
                            <span class="{badge_class}">{badge_text}</span>
                            <img src="{model['mainImage']}" style="width: 100%; height: 350px; object-fit: cover; display: block;">
                        </div>
                        <div style="padding: 1rem;">
                            <div class="model-name">{model["name"]}</div>
                            <div style="font-family: 'Cinzel', serif; font-size: 0.75rem; color: #d4af37; text-transform: uppercase; letter-spacing: 0.15em; margin: 0.3rem 0;">{model["specialty"]}</div>
                            <div class="model-location">{model["location"]}</div>
                            <div class="model-info">★ {model["rating"]} · {model["age"]} years</div>
                        </div>
                    </div>
                ''', unsafe_allow_html=True)

                # Button below card
                if st.button("VIEW PROFILE", key=f"browse{model['id']}", use_container_width=True):
                    st.session_state.selected_model_id = model['id']
                    st.session_state.page = 'profile'
                    st.rerun()

                st.markdown("<br>", unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)
    else:
        st.info("No companions match your search criteria.")

    # Footer
    show_footer()

def show_profile_page():
    model = next((m for m in models_data if m['id']==st.session_state.selected_model_id), None)
    if not model:
        st.error("Companion not found!")
        return

    # Force scroll to top of page
    st.markdown("""
        <script>
        window.parent.document.querySelector('section.main').scrollTo(0, 0);
        </script>
    """, unsafe_allow_html=True)

    if st.button("← Return to Collection"):
        st.session_state.selected_model_id = None
        st.rerun()

    st.markdown("<br>", unsafe_allow_html=True)
    col1, col2 = st.columns([2, 3])

    with col1:
        display_media(model['mainImage'])

    with col2:
        if model['availability'] == "Available":
            st.markdown(f'<span class="available-badge">Available for Engagement</span>', unsafe_allow_html=True)
        else:
            st.markdown(f'<span class="booked-badge">Currently Unavailable</span>', unsafe_allow_html=True)
        st.markdown(f'<div class="profile-header">{model["name"]}</div>', unsafe_allow_html=True)
        st.markdown(f'<div class="profile-specialty">{model["specialty"]}</div>', unsafe_allow_html=True)
        st.markdown(f'<div class="profile-detail"><span class="detail-label">Location</span><br>{model["location"]}</div>', unsafe_allow_html=True)
        st.markdown(f'<div class="profile-detail"><span class="detail-label">Physical Attributes</span><br>{model["height"]} · {model["measurements"]}</div>', unsafe_allow_html=True)
        st.markdown(f'<div class="profile-detail"><span class="detail-label">Age</span><br>{model["age"]} years</div>', unsafe_allow_html=True)
        st.markdown(f'<div class="profile-detail"><span class="detail-label">Rating</span><br>{"★" * int(model["rating"])} {model["rating"]}/5.0</div>', unsafe_allow_html=True)
        st.markdown("<br>", unsafe_allow_html=True)
        st.markdown('<div class="profile-specialty">About</div>', unsafe_allow_html=True)
        st.markdown(f'<div class="profile-bio">{model["bio"]}</div>', unsafe_allow_html=True)
        st.markdown("<br>", unsafe_allow_html=True)
        
        # Services/Tags Section
        services = model.get('services', [])
        if services:
            st.markdown('<div class="profile-specialty">Services & Specialties</div>', unsafe_allow_html=True)
            st.markdown("<br>", unsafe_allow_html=True)
            
            # Display services as elegant tags
            services_html = '<div style="display: flex; flex-wrap: wrap; gap: 0.5rem; margin-bottom: 1rem;">'
            for service in services:
                services_html += f'<span style="display: inline-block; background: rgba(212, 175, 55, 0.1); border: 1px solid rgba(212, 175, 55, 0.3); color: #d4af37; padding: 0.5rem 1rem; border-radius: 4px; font-family: \'Lora\', serif; font-size: 0.85rem; letter-spacing: 0.05em; transition: all 0.3s ease;">{service}</span>'
            services_html += '</div>'
            st.markdown(services_html, unsafe_allow_html=True)
            st.markdown("<br>", unsafe_allow_html=True)

        # Contact button that opens modal
        if st.button("Inquire About Availability", width='stretch', key="contact_btn"):
            show_contact_modal()

    st.markdown("<br><br>", unsafe_allow_html=True)

    # Portfolio Gallery - MOVED BEFORE RATES
    st.markdown('<div class="section-header">Portfolio</div>', unsafe_allow_html=True)
    st.markdown("<br>", unsafe_allow_html=True)

    gcols = st.columns(3)
    for idx, img in enumerate(model['gallery']):
        with gcols[idx % 3]:
            display_media(img)

    st.markdown("<br><br>", unsafe_allow_html=True)

    # Video Section (if videos exist)
    videos = model.get('videos', [])
    if videos:
        st.markdown('<div class="section-header">Video Portfolio</div>', unsafe_allow_html=True)
        st.markdown('<div class="section-subtitle">Get to know me better</div>', unsafe_allow_html=True)
        st.markdown("<br>", unsafe_allow_html=True)
        
        # Display videos in grid
        video_cols = st.columns(2) if len(videos) > 1 else st.columns(1)
        for idx, video in enumerate(videos):
            with video_cols[idx % len(video_cols)]:
                # Video title if provided
                if isinstance(video, dict):
                    video_title = video.get('title', f'Video {idx + 1}')
                    video_url = video.get('url', '')
                else:
                    video_title = f'Video {idx + 1}'
                    video_url = video
                
                st.markdown(f'<div style="font-family: \'Cinzel\', serif; font-size: 1.1rem; color: #d4af37; margin-bottom: 0.5rem; text-align: center;">{video_title}</div>', unsafe_allow_html=True)
                
                # Display video
                if video_url:
                    # Streamlit native video player
                    st.video(video_url)
                    
                    # Optional: Duration if provided
                    if isinstance(video, dict) and video.get('duration'):
                        st.markdown(f'<div style="text-align: center; font-family: \'Lora\', serif; font-size: 0.85rem; color: #a89968; margin-top: 0.5rem;">Duration: {video["duration"]}</div>', unsafe_allow_html=True)
                
                st.markdown("<br>", unsafe_allow_html=True)
        
        st.markdown("<br>", unsafe_allow_html=True)

    st.markdown("<br><br>", unsafe_allow_html=True)

    # Rates Section - Now AFTER Portfolio
    st.markdown('<div class="section-header">Investment</div>', unsafe_allow_html=True)
    st.markdown('<div class="section-subtitle">Exclusive engagement rates</div>', unsafe_allow_html=True)

    rates = model.get('rates', {})

    # Display rates in elegant cards
    cols = st.columns(3)
    rate_items = [
        ('30_min', '30 Minutes', rates.get('30_min', 'Contact for rates')),
        ('1_hour', '1 Hour', rates.get('1_hour', 'Contact for rates')),
        ('2_hours', '2 Hours', rates.get('2_hours', 'Contact for rates')),
        ('3_hours', '3 Hours', rates.get('3_hours', 'Contact for rates')),
        ('overnight', 'Overnight', rates.get('overnight', 'Contact for rates')),
        ('weekend', 'Weekend', rates.get('weekend', 'Contact for rates'))
    ]

    for idx, (key, label, price) in enumerate(rate_items):
        with cols[idx % 3]:
            st.markdown(f'''
                <div style="background: rgba(20, 20, 20, 0.4); border: 1px solid rgba(212, 175, 55, 0.3); padding: 2rem 1.5rem; margin: 1rem 0; text-align: center; backdrop-filter: blur(10px); box-shadow: 0 8px 32px rgba(0, 0, 0, 0.3);">
                    <div style="font-family: 'Lora', serif; font-size: 0.9rem; color: #a89968; text-transform: uppercase; letter-spacing: 0.15em; margin-bottom: 0.8rem;">{label}</div>
                    <div style="font-family: 'Cinzel', serif; font-size: 2rem; color: #d4af37; font-weight: 600; letter-spacing: 0.05em;">{price}</div>
                </div>
            ''', unsafe_allow_html=True)

    st.markdown("<br><br>", unsafe_allow_html=True)

    # Physical Information Section
    phys = model.get('physical_info', {})
    if phys:
        st.markdown('<div class="section-header">Details</div>', unsafe_allow_html=True)
        st.markdown("""
            <div class="physical-info-table">
                <div class="physical-info-row">
                    <div class="physical-info-item">
                        <span class="physical-label">Ethnicity</span>
                        <span class="physical-value">""" + phys.get('ethnicity', 'N/A') + """</span>
                    </div>
                    <div class="physical-info-item">
                        <span class="physical-label">Age</span>
                        <span class="physical-value">""" + str(model['age']) + """ years</span>
                    </div>
                </div>
                <div class="physical-info-row">
                    <div class="physical-info-item">
                        <span class="physical-label">Orientation</span>
                        <span class="physical-value">""" + phys.get('orientation', 'N/A') + """</span>
                    </div>
                    <div class="physical-info-item">
                        <span class="physical-label">Height</span>
                        <span class="physical-value">""" + model['height'] + """</span>
                    </div>
                </div>
                <div class="physical-info-row">
                    <div class="physical-info-item">
                        <span class="physical-label">Weight</span>
                        <span class="physical-value">""" + phys.get('weight', 'N/A') + """ lbs</span>
                    </div>
                    <div class="physical-info-item">
                        <span class="physical-label">Measurements</span>
                        <span class="physical-value">""" + model['measurements'] + """</span>
                    </div>
                </div>
                <div class="physical-info-row">
                    <div class="physical-info-item">
                        <span class="physical-label">Hair</span>
                        <span class="physical-value">""" + phys.get('hair_color', 'N/A') + """ · """ + phys.get('hair_length', 'N/A') + """ · """ + phys.get('hair_style', 'N/A') + """</span>
                    </div>
                    <div class="physical-info-item">
                        <span class="physical-label">Eyes</span>
                        <span class="physical-value">""" + phys.get('eye_color', 'N/A') + """</span>
                    </div>
                </div>
                <div class="physical-info-row">
                    <div class="physical-info-item">
                        <span class="physical-label">Tattoos</span>
                        <span class="physical-value">""" + phys.get('tattoos', 'N/A') + """</span>
                    </div>
                    <div class="physical-info-item">
                        <span class="physical-label">Piercings</span>
                        <span class="physical-value">""" + phys.get('piercings', 'N/A') + """</span>
                    </div>
                </div>
            </div>
        """, unsafe_allow_html=True)

    st.markdown("<br><br>", unsafe_allow_html=True)

    # Reviews Section
    st.markdown('<div class="section-header">Testimonials</div>', unsafe_allow_html=True)
    reviews = model.get('reviews', [])
    if reviews:
        for idx, review in enumerate(reviews):
            st.markdown(f"""
                <div class="review-box">
                    <div class="review-rating">★ ★ ★ ★ ★</div>
                    <div class="review-date">{review.get('date', 'N/A')}</div>
                    <div class="review-text">{review.get('text', '')}</div>
                </div>
            """, unsafe_allow_html=True)

            # Delete button only for admin
            if st.session_state.admin_logged_in:
                if st.button(f"🗑️ Delete Review", key=f"delrev_profile_{model['id']}_{idx}"):
                    reviews.pop(idx)
                    update_model(model['id'], {'reviews': reviews})
                    st.rerun()
    else:
        st.info("No testimonials yet for this companion.")

    # Add review section only for admin
    if st.session_state.admin_logged_in:
        st.markdown("<br>", unsafe_allow_html=True)
        st.markdown('<div class="luxury-subtitle">Add New Testimonial (Admin Only)</div>', unsafe_allow_html=True)
        new_review = st.text_area("Review Text", key=f"newrev_profile_{model['id']}")
        if st.button("✨ Add Review", key=f"addrev_profile_{model['id']}"):
            if new_review:
                if 'reviews' not in model:
                    model['reviews'] = []
                model['reviews'].append({
                    'text': new_review,
                    'date': datetime.now().strftime('%Y-%m-%d')
                })
                update_model(model['id'], {'reviews': model['reviews']})
                st.rerun()

    # Footer
    show_footer()

# Hidden admin access via URL parameter
if st.query_params.get("admin") == "true":
    st.session_state.page = 'admin'
    st.session_state.show_welcome = False

# Show welcome page first, then main content
if st.session_state.show_welcome:
    show_welcome_page()
else:
    show_navigation()

    if st.session_state.page == 'admin':
        show_admin_page()
    elif st.session_state.page == 'browse':
        show_browse_page()
    elif st.session_state.selected_model_id:
        show_profile_page()
    else:
        show_home_page()
