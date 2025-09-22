import os
from supabase import create_client, Client
from dotenv import load_dotenv
import logging

# Set up logging
logger = logging.getLogger(__name__)

load_dotenv()

class SupabaseClient:
    """
    A client class to handle all Supabase operations for AcadVault
    """
    
    def __init__(self):
        try:
            self.url: str = os.getenv('SUPABASE_URL')
            self.key: str = os.getenv('SUPABASE_KEY')
            
            if not self.url or not self.key:
                raise ValueError("Supabase URL and KEY must be set in environment variables")
            
            self.client: Client = create_client(self.url, self.key)
            logger.info("Supabase client initialized successfully")
            
        except Exception as e:
            logger.error(f"Failed to initialize Supabase client: {e}")
            raise
    
    def upload_file(self, bucket_name: str, file_path: str, file_content):
        """
        Upload a file to Supabase Storage
        
        Args:
            bucket_name (str): Name of the storage bucket
            file_path (str): Path where file will be stored in bucket
            file_content: File content (bytes or file-like object)
        
        Returns:
            dict: Upload response or None if failed
        """
        try:
            response = self.client.storage.from_(bucket_name).upload(
                path=file_path,
                file=file_content
            )
            logger.info(f"File uploaded successfully: {file_path}")
            return response
        except Exception as e:
            logger.error(f"Error uploading file {file_path}: {e}")
            return None
    
    def get_file_url(self, bucket_name: str, file_path: str):
        """
        Get public URL for an uploaded file
        
        Args:
            bucket_name (str): Name of the storage bucket
            file_path (str): Path of the file in the bucket
        
        Returns:
            str: Public URL of the file or None if failed
        """
        try:
            response = self.client.storage.from_(bucket_name).get_public_url(file_path)
            logger.info(f"File URL retrieved: {file_path}")
            return response
        except Exception as e:
            logger.error(f"Error getting file URL for {file_path}: {e}")
            return None
    
    def delete_file(self, bucket_name: str, file_path: str):
        """
        Delete a file from Supabase Storage
        
        Args:
            bucket_name (str): Name of the storage bucket
            file_path (str): Path of the file to delete
        
        Returns:
            bool: True if successful, False otherwise
        """
        try:
            response = self.client.storage.from_(bucket_name).remove([file_path])
            logger.info(f"File deleted successfully: {file_path}")
            return True
        except Exception as e:
            logger.error(f"Error deleting file {file_path}: {e}")
            return False
    
    def list_files(self, bucket_name: str, folder_path: str = ""):
        """
        List files in a storage bucket folder
        
        Args:
            bucket_name (str): Name of the storage bucket
            folder_path (str): Folder path to list files from
        
        Returns:
            list: List of files or empty list if failed
        """
        try:
            response = self.client.storage.from_(bucket_name).list(folder_path)
            return response
        except Exception as e:
            logger.error(f"Error listing files in {folder_path}: {e}")
            return []
    
    # User management methods
    def create_user(self, email: str, password: str, user_metadata: dict = None):
        """
        Create a new user in Supabase Auth
        
        Args:
            email (str): User's email address
            password (str): User's password
            user_metadata (dict): Additional user metadata
        
        Returns:
            dict: User creation response
        """
        try:
            response = self.client.auth.sign_up({
                "email": email,
                "password": password,
                "options": {
                    "data": user_metadata or {}
                }
            })
            return response
        except Exception as e:
            logger.error(f"Error creating user {email}: {e}")
            return None
    
    def sign_in(self, email: str, password: str):
        """
        Sign in a user
        
        Args:
            email (str): User's email
            password (str): User's password
        
        Returns:
            dict: Sign-in response
        """
        try:
            response = self.client.auth.sign_in_with_password({
                "email": email,
                "password": password
            })
            return response
        except Exception as e:
            logger.error(f"Error signing in user {email}: {e}")
            return None

# Create a global instance
supabase = SupabaseClient()