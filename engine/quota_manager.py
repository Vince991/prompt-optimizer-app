import streamlit as st
from datetime import datetime

class QuotaManager:
    def __init__(self):
        # Structure: { "YYYY-MM-DD": { "user_ip": count } }
        self.usage_data = {}

    def get_today_str(self):
        return datetime.now().strftime("%Y-%m-%d")

    def check_limit(self, user_id, limit=100):
        """
        Checks if the user has exceeded the daily limit.
        Returns True if within limit, False if exceeded.
        """
        today = self.get_today_str()
        
        # Initialize today's record if not exists
        if today not in self.usage_data:
            self.usage_data[today] = {}
            # Optional: Clean up old dates to save memory
            # self.usage_data = {today: {}} 
        
        current_count = self.usage_data[today].get(user_id, 0)
        return current_count < limit

    def increment(self, user_id):
        """
        Increments the usage count for the user.
        """
        today = self.get_today_str()
        
        if today not in self.usage_data:
            self.usage_data[today] = {}
        
        current_count = self.usage_data[today].get(user_id, 0)
        self.usage_data[today][user_id] = current_count + 1

@st.cache_resource
def get_quota_manager():
    """
    Returns a singleton instance of QuotaManager.
    Using st.cache_resource ensures the instance persists across sessions.
    """
    return QuotaManager()
