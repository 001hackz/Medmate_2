# database.py

import sqlite3
import os

class MedicalChatDB:
    def __init__(self, db_name='medical_chat.db'):
        self.db_name = db_name
        # Only create DB if it doesn't exist
        if not os.path.exists(self.db_name):
            self.init_database()
    
    def init_database(self):
        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()
        
        # Patients table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS patients (
                username TEXT PRIMARY KEY,
                password TEXT NOT NULL,
                full_name TEXT NOT NULL
            )
        ''')
        
        # Doctors table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS doctors (
                id TEXT PRIMARY KEY,
                name TEXT NOT NULL,
                specialization TEXT NOT NULL
            )
        ''')
        
        # Messages table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS messages (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                patient_username TEXT NOT NULL,
                doctor_id TEXT NOT NULL,
                message TEXT NOT NULL,
                sender_type TEXT NOT NULL,
                timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        # Default doctors
        doctors = [
            ('doc1', 'Dr. Smith', 'Cardiologist'),
            ('doc2', 'Dr. Johnson', 'Pediatrician'),
            ('doc3', 'Dr. Williams', 'Dermatologist')
        ]
        cursor.executemany(
            'INSERT INTO doctors (id, name, specialization) VALUES (?, ?, ?)',
            doctors
        )
        conn.commit()
        conn.close()
    
    def register_patient(self, username, password, full_name):
        try:
            conn = sqlite3.connect(self.db_name)
            cursor = conn.cursor()
            cursor.execute(
                'INSERT INTO patients (username, password, full_name) VALUES (?, ?, ?)',
                (username, password, full_name)
            )
            conn.commit()
            return True
        except:
            return False
        finally:
            conn.close()
    
    def verify_patient(self, username, password):
        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()
        cursor.execute(
            'SELECT * FROM patients WHERE username = ? AND password = ?',
            (username, password)
        )
        patient = cursor.fetchone()
        conn.close()
        return patient
    
    def get_all_doctors(self):
        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()
        cursor.execute('SELECT id, name, specialization FROM doctors')
        doctors = cursor.fetchall()
        conn.close()
        return doctors
    
    def send_message(self, patient_username, doctor_id, message, sender_type):
        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()
        cursor.execute(
            'INSERT INTO messages (patient_username, doctor_id, message, sender_type) VALUES (?, ?, ?, ?)',
            (patient_username, doctor_id, message, sender_type)
        )
        conn.commit()
        conn.close()
        return True
    
    def get_conversation(self, patient_username, doctor_id):
        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()
        cursor.execute('''
            SELECT m.message, m.sender_type, m.timestamp, p.full_name, d.name
            FROM messages m
            LEFT JOIN patients p ON m.patient_username = p.username
            LEFT JOIN doctors d ON m.doctor_id = d.id
            WHERE m.patient_username = ? AND m.doctor_id = ?
            ORDER BY m.timestamp
        ''', (patient_username, doctor_id))
        messages = cursor.fetchall()
        conn.close()
        return messages
    
    def get_doctor_conversations(self, doctor_id):
        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()
        cursor.execute('''
            SELECT DISTINCT p.username, p.full_name
            FROM messages m
            JOIN patients p ON m.patient_username = p.username
            WHERE m.doctor_id = ?
            ORDER BY p.full_name
        ''', (doctor_id,))
        patients = cursor.fetchall()
        conn.close()
        return patients
    
    def debug_messages(self):
        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()
        cursor.execute('''
            SELECT m.*, p.full_name, d.name 
            FROM messages m
            LEFT JOIN patients p ON m.patient_username = p.username
            LEFT JOIN doctors d ON m.doctor_id = d.id
            ORDER BY m.timestamp
        ''')
        messages = cursor.fetchall()
        conn.close()
        return messages