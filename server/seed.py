#!/usr/bin/env python3

from app import app
from models import db, Message

if __name__ == '__main__':
    with app.app_context():
        print("Starting seed...")
        
        # Clear existing data
        Message.query.delete()
        
        # Create sample messages
        messages = [
            Message(body="Hello world!", username="Liza"),
            Message(body="This is a great app!", username="Duane"),
            Message(body="Flask is awesome", username="Ian"),
            Message(body="React + Flask = ❤️", username="Sarah"),
        ]
        
        db.session.add_all(messages)
        db.session.commit()
        
        print("Seed completed!")