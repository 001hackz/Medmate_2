from kivy.app import App
from kivy.lang import Builder
from kivy.utils import platform
from kivy.uix.screenmanager import Screen, ScreenManager
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.scrollview import ScrollView
from kivy.uix.anchorlayout import AnchorLayout
from kivy.uix.stacklayout import StackLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.spinner import Spinner
from kivy.utils import get_color_from_hex
from kivy.uix.recycleview import RecycleView
from kivy.uix.progressbar import ProgressBar
from kivy.properties import StringProperty
from kivy.core.window import Window
from kivy.clock import Clock
from datetime import datetime
from kivy.uix.spinner import Spinner
from kivy.uix.popup import Popup
import random
import requests
from dotenv import load_dotenv
from kivy.utils import get_color_from_hex, platform
from screens.dietician_screen import DieticianScreen
from screens.profile_screen import ProfileScreen
from screens.chat_screen import ChatScreen
from ai_response import send_chat_message
from kivy.uix.label import Label
from screens.profile_screen import ProfileScreen
from kivy.clock import Clock
from kivy.uix.image import Image
from screens.chat_screen import ChatScreen
from kivy.metrics import dp
import re
from kivy.uix.behaviors import ButtonBehavior
import webbrowser

# Import the database
from database import MedicalChatDB

# Initialize database globally
db = MedicalChatDB()

class ai_chatapp(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        
        # Main layout
        layout = BoxLayout(orientation="vertical", padding=40, spacing=20)
        
        # App logo/icon
        logo = Image(
            source="Mage.jpg",  # Replace with your logo path
            size_hint=(None, None),
            size=(100, 100),
            pos_hint={"center_x": 0.5}
        )
        
        # Welcome label
        welcome = Label(
            text="Healthcare Assistant",
            font_size="32sp",
            size_hint_y=0.2,
            color=get_color_from_hex("#2196F3"),
            bold=True
        )
        
        # Buttons layout
        buttons_layout = BoxLayout(orientation="vertical", spacing=25, size_hint_y=0.5)
        
        profile_btn = Button(
            text="My Profile",
            size_hint_y=None,
            height="70dp",
            background_color=get_color_from_hex("#2196F3"),
            background_normal="",
            font_size="18sp",
            bold=True
        )
        profile_btn.bind(on_press=lambda x: self.switch_screen("profile"))
        
        chat_btn = Button(
            text="AI Health Assistant",
            size_hint_y=None,
            height="70dp",
            background_color=get_color_from_hex("#4CAF50"),
            background_normal="",
            font_size="18sp",
            bold=True
        )
        chat_btn.bind(on_press=lambda x: self.switch_screen("chat"))
        
        dietician_btn = Button(
            text="Dietician",
            size_hint_y=None,
            height="70dp",
            background_color=get_color_from_hex("#FFC107"),
            background_normal="",
            font_size="18sp",
            bold=True
        )
        dietician_btn.bind(on_press=lambda x: self.switch_screen("dietician"))

        # Back Button
        back_btn = Button(
            text="Back to Home",
            size_hint_y=None,
            height="70dp",
            background_color=get_color_from_hex("#FF5722"),
            background_normal="",
            font_size="18sp",
            bold=True
        )
        back_btn.bind(on_press=lambda x: self.switch_screen("Extra"))

        # Add widgets
        layout.add_widget(logo)
        layout.add_widget(welcome)
        layout.add_widget(buttons_layout)
        buttons_layout.add_widget(profile_btn)
        buttons_layout.add_widget(chat_btn)
        buttons_layout.add_widget(dietician_btn)
        buttons_layout.add_widget(back_btn)
        
        self.add_widget(layout)

    def switch_screen(self, screen_name):
        """Helper function to switch between screens"""
        self.manager.current = screen_name


class HealthTips:
    def __init__(self):
        self.tips = [
            "Drink enough water every day!",
            "Exercise for at least 30 minutes daily.",
            "Eat a balanced diet with plenty of fruits and vegetables.",
            "Get 7-8 hours of sleep every night.",
            "Wash your hands regularly to avoid germs.",
            "Take breaks to reduce stress throughout the day.",
            "Don't skip breakfast! Start your day with healthy food.",
            "Avoid smoking and excessive alcohol consumption.",
            "Practice good posture to avoid back pain.",
            "Get regular checkups to monitor your health."
        ]
    
    def get_random_tip(self):
        return random.choice(self.tips)


class TipScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.health_tips = HealthTips()

class PageScreen(Screen):
    def show_health_tip(self):
        tip = HealthTips().get_random_tip()
        popup = Popup(
            title='Health Tip',
            content=Label(text=tip),
            size_hint=(None, None),
            size=(300, 150)
        )
        popup.open()

# LoginScreen - Updated with database integration
class LoginScreen(Screen):
    def validate_login(self):
        email = self.ids.email.text.strip()
        password = self.ids.password.text.strip()

        if not email or not password:
            self.ids.error_label.text = "All fields are required!"
            return

        # Verify patient credentials using database
        patient = db.verify_patient(email, password)
        
        if patient:
            # Store logged-in user globally
            App.get_running_app().current_user = email
            App.get_running_app().current_user_name = patient[2]  # full_name
            self.ids.error_label.text = "Login successful!"
            self.manager.current = "home"
        else:
            self.ids.error_label.text = "Invalid credentials!"


# SignUpScreen - Updated with database integration
class SignUpScreen(Screen):
    def validate_signup(self):
        email = self.ids.email.text.strip()
        password = self.ids.password.text.strip()

        if not email or not password:
            self.ids.error_label.text = "All fields are required!"
            return

        if "@" not in email:
            self.ids.error_label.text = "Invalid email format!"
            return 

        if len(password) < 6:
            self.ids.error_label.text = "Password too short!"
            return

        # Store temporary signup data
        App.get_running_app().temp_email = email
        App.get_running_app().temp_password = password

        self.ids.error_label.text = "Sign up successful!"
        self.manager.current = "nxt"



class NghtScreen(Screen):
    pass

class CommunityScreen(Screen):
    pass

# Updated screen classes for main.py - Replace the existing ones

class NxtScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.preference_spinner_values = [
            "Ghana", "Nigeria", "Kenya", "South Africa", "Egypt", 
            "France", "Germany", "Italy", "Spain", "United Kingdom", 
            "China", "India", "Japan", "South Korea", "Indonesia", 
            "USA", "Canada", "Mexico", "Brazil", "Argentina", 
            "Colombia", "Australia", "New Zealand"
        ]

    def on_enter(self):
        self.ids.preference_spinner.values = self.preference_spinner_values
        
    def validate_Nxt(self):
        if not hasattr(self.ids, "name_input") or \
           not hasattr(self.ids, "age_input") or \
           not hasattr(self.ids, "error_label") or \
           not hasattr(self.ids, "preference_spinner"):
            print("Error: One or more widget IDs are missing in the .kv file.")
            return
        
        name = self.ids.name_input.text.strip()
        age = self.ids.age_input.text.strip()
        country = self.ids.preference_spinner.text

        if not name or not age:
            self.ids.error_label.text = "All fields are required!"
            return
        
        if country == "Select Country":
            self.ids.error_label.text = "Please select a country!"
            return
        
        try:
            age_int = int(age)
            if age_int < 1 or age_int > 150:
                self.ids.error_label.text = "Please enter a valid age!"
                return
        except ValueError:
            self.ids.error_label.text = "Age must be a number!"
            return
        
        # Register patient in database with all information
        app = App.get_running_app()
        success = db.register_patient(
            username=app.temp_email,
            password=app.temp_password,
            full_name=name,
            age=age_int,
            country=country
        )
        
        if success:
            app.current_user = app.temp_email
            app.current_user_name = name
            self.ids.error_label.text = "Registration successful!"
            
            # Show success popup
            popup = Popup(
                title='Success!',
                content=Label(text=f'Welcome {name}!\nYour account has been created.'),
                size_hint=(None, None),
                size=(300, 200)
            )
            popup.open()
            
            # Navigate to home screen after a short delay
            Clock.schedule_once(lambda dt: self.go_to_home(), 2)
        else:
            self.ids.error_label.text = "Username already exists!"
    
    def go_to_home(self):
        if self.manager:
            self.manager.current = "home"
    
    def update_spinner_text(self, spinner, text):
        if hasattr(self.ids, "country_input"):
            self.ids.country_input.text = text


class EditPatientScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)

    def on_enter(self):
        """Load current patient information when screen opens"""
        app = App.get_running_app()
        if hasattr(app, 'current_user') and app.current_user:
            profile = db.get_patient_profile(app.current_user)
            if profile:
                # Populate fields with existing data
                if hasattr(self.ids, 'name_input'):
                    self.ids.name_input.text = profile.get('full_name', '')
                if hasattr(self.ids, 'age_input'):
                    self.ids.age_input.text = str(profile.get('age', ''))
                if hasattr(self.ids, 'country_input'):
                    self.ids.country_input.text = profile.get('country', '')
                if hasattr(self.ids, 'phone_input'):
                    self.ids.phone_input.text = profile.get('phone', '')
                if hasattr(self.ids, 'gender_spinner'):
                    gender = profile.get('gender', 'Select Gender')
                    self.ids.gender_spinner.text = gender if gender else 'Select Gender'
                if hasattr(self.ids, 'blood_type_spinner'):
                    blood_type = profile.get('blood_type', 'Select Blood Type')
                    self.ids.blood_type_spinner.text = blood_type if blood_type else 'Select Blood Type'
                if hasattr(self.ids, 'emergency_contact_input'):
                    self.ids.emergency_contact_input.text = profile.get('emergency_contact', '')
                if hasattr(self.ids, 'medical_history_input'):
                    self.ids.medical_history_input.text = profile.get('medical_history', '')
                if hasattr(self.ids, 'current_medications_input'):
                    self.ids.current_medications_input.text = profile.get('current_medications', '')
                if hasattr(self.ids, 'allergies_input'):
                    self.ids.allergies_input.text = profile.get('allergies', '')

    def Save_Changes(self, instance):
        app = App.get_running_app()
        
        if not hasattr(app, 'current_user') or not app.current_user:
            popup = Popup(
                title='Error',
                content=Label(text='No user logged in!'),
                size_hint=(None, None),
                size=(300, 150)
            )
            popup.open()
            return
        
        # Collect all profile data
        profile_data = {}
        
        if hasattr(self.ids, 'name_input') and self.ids.name_input.text.strip():
            profile_data['full_name'] = self.ids.name_input.text.strip()
        
        if hasattr(self.ids, 'age_input') and self.ids.age_input.text.strip():
            try:
                profile_data['age'] = int(self.ids.age_input.text.strip())
            except ValueError:
                pass
        
        if hasattr(self.ids, 'country_input') and self.ids.country_input.text.strip():
            profile_data['country'] = self.ids.country_input.text.strip()
        
        if hasattr(self.ids, 'phone_input') and self.ids.phone_input.text.strip():
            profile_data['phone'] = self.ids.phone_input.text.strip()
        
        if hasattr(self.ids, 'gender_spinner'):
            gender = self.ids.gender_spinner.text
            if gender != 'Select Gender':
                profile_data['gender'] = gender
        
        if hasattr(self.ids, 'blood_type_spinner'):
            blood_type = self.ids.blood_type_spinner.text
            if blood_type != 'Select Blood Type':
                profile_data['blood_type'] = blood_type
        
        if hasattr(self.ids, 'emergency_contact_input'):
            profile_data['emergency_contact'] = self.ids.emergency_contact_input.text.strip()
        
        if hasattr(self.ids, 'medical_history_input'):
            profile_data['medical_history'] = self.ids.medical_history_input.text.strip()
        
        if hasattr(self.ids, 'current_medications_input'):
            profile_data['current_medications'] = self.ids.current_medications_input.text.strip()
        
        if hasattr(self.ids, 'allergies_input'):
            profile_data['allergies'] = self.ids.allergies_input.text.strip()
        
        # Update database
        success = db.update_patient_profile(app.current_user, **profile_data)
        
        if success:
            # Update app variables
            if 'full_name' in profile_data:
                app.current_user_name = profile_data['full_name']
            
            # Update profile screen
            profile_screen = self.manager.get_screen('patientprofile')
            if 'full_name' in profile_data:
                profile_screen.patient_name = profile_data['full_name']
            if 'age' in profile_data:
                profile_screen.patient_age = str(profile_data['age'])
            if 'country' in profile_data:
                profile_screen.patient_condition = profile_data['country']
            
            popup = Popup(
                title='Success',
                content=Label(text='Profile updated successfully!'),
                size_hint=(None, None),
                size=(300, 150)
            )
            popup.open()
        else:
            popup = Popup(
                title='Error',
                content=Label(text='Failed to update profile'),
                size_hint=(None, None),
                size=(300, 150)
            )
            popup.open()


class PatientProfileScreen(Screen):
    patient_name = StringProperty("Unknown")
    patient_age = StringProperty("Unknown")
    patient_condition = StringProperty("Unknown")
    patient_email = StringProperty("")
    patient_phone = StringProperty("")
    patient_country = StringProperty("")
    patient_gender = StringProperty("")
    patient_blood_type = StringProperty("")

    def on_enter(self):
        """Load patient profile when screen is entered"""
        app = App.get_running_app()
        if hasattr(app, 'current_user') and app.current_user:
            profile = db.get_patient_profile(app.current_user)
            if profile:
                self.patient_name = profile.get('full_name', 'Unknown')
                self.patient_age = str(profile.get('age', 'Unknown'))
                self.patient_email = profile.get('username', '')
                self.patient_phone = profile.get('phone', 'Not provided')
                self.patient_country = profile.get('country', 'Not provided')
                self.patient_gender = profile.get('gender', 'Not provided')
                self.patient_blood_type = profile.get('blood_type', 'Not provided')
                
                # Update condition with more info
                conditions = []
                if profile.get('chronic_conditions'):
                    conditions.append(profile['chronic_conditions'])
                if profile.get('allergies'):
                    conditions.append(f"Allergies: {profile['allergies']}")
                
                self.patient_condition = '; '.join(conditions) if conditions else 'No conditions reported'

    def update_profile(self, name, age, condition):
        """Update profile display"""
        self.patient_name = name
        self.patient_age = age
        self.patient_condition = condition
    
    def view_medical_records(self):
        """View medical records (to be implemented)"""
        popup = Popup(
            title='Medical Records',
            content=Label(text='Medical records feature coming soon!'),
            size_hint=(None, None),
            size=(300, 150)
        )
        popup.open()
    
    def view_appointments(self):
        """View appointments (to be implemented)"""
        app = App.get_running_app()
        if hasattr(app, 'current_user') and app.current_user:
            appointments = db.get_patient_appointments(app.current_user)
            
            if appointments:
                appt_text = "Your Appointments:\n\n"
                for appt in appointments:
                    appt_text += f"Dr. {appt[1]} - {appt[2]}\n"
                    appt_text += f"Date: {appt[3]}\n"
                    appt_text += f"Status: {appt[5]}\n\n"
            else:
                appt_text = "No appointments scheduled"
            
            popup = Popup(
                title='Appointments',
                content=Label(text=appt_text),
                size_hint=(0.9, 0.7)
            )
            popup.open()
            
class ResearchScreen(Screen):
    """Screen for accessing health research resources and archives"""
    
    # WHO Resources
    def open_who_website(self):
        webbrowser.open('https://www.who.int/')
    
    def open_who_publications(self):
        webbrowser.open('https://www.who.int/publications')
    
    def open_who_data(self):
        webbrowser.open('https://www.who.int/data/gho')
    
    def open_who_news(self):
        webbrowser.open('https://www.who.int/news')
    
    # Medical Databases
    def open_pubmed(self):
        webbrowser.open('https://pubmed.ncbi.nlm.nih.gov/')
    
    def open_pubmed_central(self):
        """Open PubMed Central (Free full-text articles)"""
        webbrowser.open('https://www.ncbi.nlm.nih.gov/pmc/')
    
    def open_medline(self):
        """Open MEDLINE database"""
        webbrowser.open('https://www.nlm.nih.gov/medline/medline_overview.html')
    
    # Medical Archives
    def open_cochrane(self):
        """Open Cochrane Library - Systematic Reviews"""
        webbrowser.open('https://www.cochranelibrary.com/')
    
    def open_europe_pmc(self):
        """Open Europe PMC - Life Sciences Literature"""
        webbrowser.open('https://europepmc.org/')
    
    def open_clinical_trials(self):
        """Open ClinicalTrials.gov"""
        webbrowser.open('https://clinicaltrials.gov/')
    
    def open_arxiv_medicine(self):
        """Open arXiv Quantitative Biology"""
        webbrowser.open('https://arxiv.org/archive/q-bio')
    
    def open_google_scholar(self):
        """Open Google Scholar"""
        webbrowser.open('https://scholar.google.com/')
    
    # Health Organizations
    def open_cdc(self):
        webbrowser.open('https://www.cdc.gov/')
    
    def open_nih(self):
        webbrowser.open('https://www.nih.gov/')
    
    def open_fda(self):
        """Open FDA (Food and Drug Administration)"""
        webbrowser.open('https://www.fda.gov/')
    
    # Medical Journals
    def open_bmj(self):
        webbrowser.open('https://www.bmj.com/')
    
    def open_lancet(self):
        webbrowser.open('https://www.thelancet.com/')
    
    def open_nejm(self):
        webbrowser.open('https://www.nejm.org/')
    
    def open_jama(self):
        """Open JAMA (Journal of American Medical Association)"""
        webbrowser.open('https://jamanetwork.com/')
    
    def open_nature_medicine(self):
        """Open Nature Medicine"""
        webbrowser.open('https://www.nature.com/nm/')



class NewsScreen(Screen):
    """Screen for accessing health news and updates"""
    
    def open_who_news(self):
        """Open WHO News"""
        webbrowser.open('https://www.who.int/news')
    
    def open_who_emergencies(self):
        """Open WHO Emergency Updates"""
        webbrowser.open('https://www.who.int/emergencies')
    
    def open_who_outbreaks(self):
        """Open WHO Disease Outbreak News"""
        webbrowser.open('https://www.who.int/emergencies/disease-outbreak-news')
    
    def open_cdc_news(self):
        """Open CDC Newsroom"""
        webbrowser.open('https://www.cdc.gov/media/index.html')
    
    def open_nih_news(self):
        """Open NIH News"""
        webbrowser.open('https://www.nih.gov/news-events')
    
    def open_medscape_news(self):
        """Open Medscape Medical News"""
        webbrowser.open('https://www.medscape.com/medical-news')
    
    def open_nature_medicine(self):
        """Open Nature Medicine News"""
        webbrowser.open('https://www.nature.com/nm/')
    
    def open_science_daily(self):
        """Open Science Daily Health News"""
        webbrowser.open('https://www.sciencedaily.com/news/health_medicine/')
    
    def open_medical_news_today(self):
        """Open Medical News Today"""
        webbrowser.open('https://www.medicalnewstoday.com/')
    
    def open_healthline_news(self):
        """Open Healthline News"""
        webbrowser.open('https://www.healthline.com/health-news')

class PatientScreen(Screen):
    pass

class HomeScreen(Screen):
    pass

class ExtraScreen(Screen):   
    pass

class ContactUsScreen(Screen):
    pass

class PatientProfileScreen(Screen):
    patient_name = StringProperty("Unknown")
    patient_age = StringProperty("Unknown")
    patient_condition = StringProperty("Unknown")

    def update_profile(self, name, age, condition):
        self.patient_name = name
        self.patient_age = age
        self.patient_condition = condition

class EditPatientScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)

    def Save_Changes(self, instance):
        name = self.ids.name_input.text
        age = self.ids.age_input.text
        country = self.ids.country_input.text
        medical_history = self.ids.medical_history_input.text
        current_medications = self.ids.current_medications_input.text
        current_activities = self.ids.current_activities_input.text

        profile_screen = self.manager.get_screen('patientprofile')
        profile_screen.update_profile(name, age, country)

        print(f"Name: {name}, Age: {age}, Country: {country}")
        print(f"Medical History: {medical_history}")
        print(f"Current Medications: {current_medications}")
        print(f"Current Activities: {current_activities}")
        
        popup = Popup(
            title='Success',
            content=Label(text='Profile saved successfully!'),
            size_hint=(None, None),
            size=(300, 150)
        )
        popup.open()

class ContactListScreen(Screen):
    def on_enter(self):
        # Load doctors from database
        self.load_doctors()
    
    def load_doctors(self):
        doctors = db.get_all_doctors()
        # Populate the screen with doctors
        # You'll need to add this logic based on your UI design

class PatientsScreen(Screen):
    def on_enter(self):
        # Load patients for the logged-in doctor
        app = App.get_running_app()
        if hasattr(app, 'current_doctor_id'):
            patients = db.get_doctor_conversations(app.current_doctor_id)
            # Populate the screen with patients
            # You'll need to add this logic based on your UI design

# Updated chat screens with database integration
class PatientschatScreen1(Screen):
    def send_message(self):
        timestamp = datetime.now().strftime("%H:%M")
        chat_input = self.ids.get('chat_input')
        chat_messages = self.ids.get('chat_messages')
        if not chat_input or not chat_messages:
            print("Error: chat_input or chat_messages not found in ids.")
            return
        message = chat_input.text.strip()
        if message:
            chat_messages.text += f"\nYou ({timestamp}): {message}"
            chat_input.text = ""
            chat_messages.parent.scroll_y = 0



class PatientschatScreen2(Screen):
    def send_message(self):
        timestamp = datetime.now().strftime("%H:%M")
        chat_input = self.ids.get('chat_input')
        chat_messages = self.ids.get('chat_messages')
        if not chat_input or not chat_messages:
            print("Error: chat_input or chat_messages not found in ids.")
            return
        message = chat_input.text.strip()
        if message:
            chat_messages.text += f"\nYou ({timestamp}): {message}"
            chat_input.text = ""
            chat_messages.parent.scroll_y = 0


class PatientschatScreen3(Screen):
    def send_message(self):
        timestamp = datetime.now().strftime("%H:%M")
        chat_input = self.ids.get('chat_input')
        chat_messages = self.ids.get('chat_messages')
        if not chat_input or not chat_messages:
            print("Error: chat_input or chat_messages not found in ids.")
            return
        message = chat_input.text.strip()
        if message:
            chat_messages.text += f"\nYou ({timestamp}): {message}"
            chat_input.text = ""
            chat_messages.parent.scroll_y = 0

class PatientschatScreen4(Screen):
    def send_message(self):
        timestamp = datetime.now().strftime("%H:%M")
        chat_input = self.ids.get('chat_input')
        chat_messages = self.ids.get('chat_messages')
        if not chat_input or not chat_messages:
            print("Error: chat_input or chat_messages not found in ids.")
            return
        message = chat_input.text.strip()
        if message:
            chat_messages.text += f"\nYou ({timestamp}): {message}"
            chat_input.text = ""
            chat_messages.parent.scroll_y = 0

class SignUpDocScreen(Screen):
    def validate_signupdoc(self):
        email = self.ids.email.text.strip()
        password = self.ids.password.text.strip()
        license = self.ids.license.text.strip()

        if not email or not password or not license:
            self.ids.error_label.text = "All fields are required!"
            return

        if "@" not in email:
            self.ids.error_label.text = "Invalid email format!"
            return 

        if len(password) < 6:
            self.ids.error_label.text = "Password too short!"
            return
        
        license_pattern = r'^[A-Za-z]{3}/[A-Za-z]{2}/\d{4}$'
        if not re.match(license_pattern, license):
            self.ids.error_label.text = "Invalid license format!"
            return

        App.get_running_app().temp_email = email
        App.get_running_app().temp_password = password
        App.get_running_app().temp_license = license

        self.ids.error_label.text = "Sign up successful!"
        self.manager.current = "nun"


class LoginDocScreen(Screen):
    def validate_logindoc(self):
        email = self.ids.email.text.strip()
        password = self.ids.password.text.strip()
        license = self.ids.license.text.strip()

        if not email or not password or not license:
            self.ids.error_label.text = "All fields are required!"
            return

        if "@" not in email:
            self.ids.error_label.text = "Invalid email format!"
            return

        license_pattern = r'^[A-Za-z]{3}/[A-Za-z]{2}/\d{4}$'
        if not re.match(license_pattern, license):
            self.ids.error_label.text = "Invalid license format!"
            return

        # Store doctor session
        App.get_running_app().current_doctor_id = "doc1"  # You can map license to doctor_id
        
        self.ids.error_label.text = "Login successful!"
        self.manager.current = "nun"

class Dietician2Screen(Screen):
    def generate_suggestion(self):
        name = self.ids.name_input.text.strip() or "User"
        preference = self.ids.preference_spinner.text.lower()
        allergies = self.ids.allergies_input.text.lower().split(",") if self.ids.allergies_input.text else []
        goal = self.ids.goal_spinner.text.lower()

        meal_database = {
            "vegetarian": [
                {"Eba and Egusi Soup": ["cassava", "egusi", "spinach", "tomatoes", "palm oil"]},
                {"Jollof Rice with Plantains": ["rice", "tomato", "onion", "bell pepper", "plantains"]},
            ],
            "vegan": [
                {"Red Red": ["beans", "palm oil", "plantains", "tomato", "onions"]},
            ],
            "omnivorous": [
                {"Banku and Okra Soup": ["banku", "okra", "fish", "goat meat", "palm oil"]},
            ]
        }

        suggested_meals = meal_database.get(preference, meal_database["omnivorous"])
        for allergen in allergies:
            suggested_meals = [
                meal for meal in suggested_meals
                if allergen not in [ingredient for ingredients in meal.values() for ingredient in ingredients]
            ]

        if suggested_meals:
            meal_choice = random.choice(suggested_meals)
            meal_name = list(meal_choice.keys())[0]
            meal_ingredients = ", ".join(list(meal_choice.values())[0])
            meal_suggestion = f"{meal_name}\nIngredients: {meal_ingredients}"
        else:
            meal_suggestion = "Sorry, no suitable meal found based on your preferences."

        popup_content = Label(text=f"Hi {name}, based on your input:\n\n{meal_suggestion}")
        suggestion_popup = Popup(
            title="Your Meal Suggestion",
            content=popup_content,
            size_hint=(0.8, 0.4),
        )
        suggestion_popup.open()

class AboutScreen(Screen):
    pass

class SymptomCheckerScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)

    def Analyze_Symptoms(self, instance):
        symptoms = self.ids.symptom_input.text.strip() 
        
        result_label = self.ids.get('result_label')
        if result_label:
            result_label.text = "🔍 Analyzing your symptoms..."
        else:
            print("Error: 'result_label' not found in self.ids")

        if not symptoms:
            self.ids.result_label.text = "⚠ Please enter your symptoms."
            return

        self.ids.progress_bar.value = 10
        self.ids.result_label.text = "🔍 Analyzing your symptoms..."

        Clock.schedule_once(lambda dt: self.update_progress(30), 0.5)
        Clock.schedule_once(lambda dt: self.update_progress(60), 1.0)
        Clock.schedule_once(lambda dt: self.send_request(symptoms), 1.5)

    def update_progress(self, value):
        self.ids.progress_bar.value = value

    def send_request(self, symptoms):
        try:
            response = requests.post(
                "http://127.0.0.1:5000/check", 
                json={"symptoms": symptoms}, 
                timeout=10
            )

            if response.status_code == 200:
                data = response.json()
                analysis = data.get("analysis", "No analysis available.")
                self.ids.result_label.text = f"🩺 {analysis}"
                self.update_progress(100)
            else:
                self.ids.result_label.text = "⚠ Error: Server unavailable."
                self.update_progress(0)
        
        except requests.exceptions.Timeout:
            self.ids.result_label.text = "⏳ Server took too long to respond. Try again."
            self.update_progress(0)

        except requests.exceptions.RequestException as e:
            self.ids.result_label.text = f"❌ Connection Error: {e}"
            self.update_progress(0)

class ConversationScreen(Screen):
    MEDICINE_SUGGESTIONS = {
        "cold": "Paracetamol, Cough Syrup",
        "fever": "Ibuprofen, Acetaminophen",
        "headache": "Aspirin, Naproxen",
        "stomach ache": "Antacid, Buscopan",
    }

    def suggest_medicine(self, disease_name):
        disease_name = disease_name.lower()
        return self.MEDICINE_SUGGESTIONS.get(disease_name, "Consult a healthcare professional.")

class chatapp1Screen(Screen):
    pass

class IconButton(ButtonBehavior, Image):
    pass

class Chat1Screen(Screen):
    def send_message(self):
        chat_input = self.ids.chat_input
        chat_messages = self.ids.chat_messages
        message = chat_input.text.strip()
        if message:
            chat_messages.text += f"\nYou: {message}"
            chat_input.text = ""
            chat_messages.texture_update()
            chat_messages.parent.scroll_y = 0

class Chat2Screen(Screen):
    def send_message(self):
        chat_input = self.ids.chat_input
        chat_messages = self.ids.chat_messages
        message = chat_input.text.strip()
        if message:
            chat_messages.text += f"\nYou: {message}"
            chat_input.text = ""
            chat_messages.texture_update()
            chat_messages.parent.scroll_y = 0

class Chat3Screen(Screen):
    def send_message(self):
        chat_input = self.ids.chat_input
        chat_messages = self.ids.chat_messages
        message = chat_input.text.strip()
        if message:
            chat_messages.text += f"\nYou: {message}"
            chat_input.text = ""
            chat_messages.texture_update()
            chat_messages.parent.scroll_y = 0

class Chat4Screen(Screen):
    def send_message(self):
        chat_input = self.ids.chat_input
        chat_messages = self.ids.chat_messages
        message = chat_input.text.strip()
        if message:
            chat_messages.text += f"\nYou: {message}"
            chat_input.text = ""
            chat_messages.texture_update()
            chat_messages.parent.scroll_y = 0            
            
class AIAssistantButton(ButtonBehavior, BoxLayout):
    pass         

class CommnityScreen(Screen):
    pass

class CommunityChatScreen_1(Screen):
    community_name = "Community Chat"

    def send_message(self):
        message = self.ids.message_input.text.strip()
        if message:
            self.ids.messages_container.add_widget(
                Label(
                    text=message,
                    size_hint_y=None,
                    height=30,
                    halign='left',
                    valign='middle',
                    text_size=(self.width, None)
                )
            )
            self.ids.message_input.text = ""
            self.ids.scroll.scroll_y = 0

class CommunityChatScreen_2(Screen):
    community_name = "Community Chat"

    def send_message(self):
        message = self.ids.message_input.text.strip()
        if message:
            self.ids.messages_container.add_widget(
                Label(
                    text=message,
                    size_hint_y=None,
                    height=30,
                    halign='left',
                    valign='middle',
                    text_size=(self.width, None)
                )
            )
            self.ids.message_input.text = ""
            self.ids.scroll.scroll_y = 0

class CommunityChatScreen_3(Screen):
    community_name = "Community Chat"

    def send_message(self):
        message = self.ids.message_input.text.strip()
        if message:
            self.ids.messages_container.add_widget(
                Label(
                    text=message,
                    size_hint_y=None,
                    height=30,
                    halign='left',
                    valign='middle',
                    text_size=(self.width, None)
                )
            )
            self.ids.message_input.text = ""
            self.ids.scroll.scroll_y = 0


class MedMateApp(App):
    # Global user session variables
    current_user = None
    current_user_name = None
    current_doctor_id = None
    temp_email = None
    temp_password = None
    
    def build(self):
        if platform != 'android':
            Window.size = (400, 600)

        
        sm = ScreenManager()
        sm.add_widget(PageScreen(name="page"))
        sm.add_widget(TipScreen(name="tip"))
        sm.add_widget(LoginScreen(name="login"))
        sm.add_widget(SignUpScreen(name="signup"))
        sm.add_widget(NxtScreen(name="nxt"))
        sm.add_widget(NghtScreen(name="nun"))
        sm.add_widget(CommunityScreen(name="Com"))
        sm.add_widget(ResearchScreen(name="Research"))
        sm.add_widget(NewsScreen(name="News"))
        sm.add_widget(PatientScreen(name="pat"))
        sm.add_widget(HomeScreen(name="home"))
        sm.add_widget(ExtraScreen(name="Extra"))
        sm.add_widget(PatientProfileScreen(name="patientprofile"))
        sm.add_widget(EditPatientScreen(name="editpatient"))        
        sm.add_widget(ContactListScreen(name="contact_list"))
        sm.add_widget(ConversationScreen(name="conversation"))
        sm.add_widget(Chat1Screen(name="chat.02"))
        sm.add_widget(Chat3Screen(name="chat2"))
        sm.add_widget(PatientsScreen(name="Patients"))
        sm.add_widget(PatientschatScreen1(name="chat.1"))
        sm.add_widget(PatientschatScreen2(name="chat.2"))
        sm.add_widget(PatientschatScreen3(name="chat.3"))
        sm.add_widget(PatientschatScreen4(name="chat.4"))
        sm.add_widget(SymptomCheckerScreen(name="Sym"))
        sm.add_widget(SignUpDocScreen(name="signup.doc"))
        sm.add_widget(AboutScreen(name="About"))
        sm.add_widget(LoginDocScreen(name="login.doc"))
        sm.add_widget(Dietician2Screen(name="Dietician"))
        sm.add_widget(ProfileScreen(name='profile'))
        sm.add_widget(ChatScreen(name='chat'))
        sm.add_widget(DieticianScreen(name='dietician'))
        sm.add_widget(ai_chatapp(name='ai_chatapp'))
        sm.add_widget(Chat2Screen(name="chat.03"))
        sm.add_widget(CommunityChatScreen_1(name="Surgeons"))
        sm.add_widget(CommunityChatScreen_2(name="Dieticians"))
        sm.add_widget(CommunityChatScreen_3(name="Pediatricians"))
        sm.add_widget(CommunityScreen(name="Community"))
        
        Clock.schedule_once(self.show_tip_popup, 0.5)
        return sm

    def show_tip_popup(self, *args):
        health_tips = HealthTips()
        tip = health_tips.get_random_tip()
        
        content = BoxLayout(orientation='vertical')
        content.add_widget(Label(text=tip, size_hint_y=None, height=44))
        close_button = Button(text="Thanks", size_hint_y=None, height=44)
        close_button.bind(on_press=self.close_popup)
        content.add_widget(close_button)

        self.popup = Popup(title="Health Tip", content=content, size_hint=(0.8, 0.4))
        self.popup.open()

    def close_popup(self, instance):
        self.popup.dismiss()


if __name__ == "__main__":
    MedMateApp().run()