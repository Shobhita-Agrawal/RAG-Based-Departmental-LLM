from office365.sharepoint.client_context import ClientContext, ClientCredential


from dotenv import load_dotenv
import os
import tempfile

class SessionAuth:
    
    def __init__(self):
        
        load_dotenv()
        
        CLIENT_ID = os.getenv('CLIENT_ID')
        CLIENT_SECRET = os.getenv('CLIENT_SECRET_AZURE')
        SHAREPOINT_URL = os.getenv('TEST_DATA_URL')
        
        self.client_credentials = ClientCredential(
            
            client_id= CLIENT_ID,
            client_secret= CLIENT_SECRET
        
        )
        
        self.url = SHAREPOINT_URL
        
        self.ctx = ClientContext(self.url).with_client_credentials(self.client_credentials.clientId, self.client_credentials.clientSecret)
        

if __name__ == '__main__':
    
    current_session = SessionAuth()
    
    file_url = "IT Governance/Department LLM Initiative/02. Data Understanding/PoC/Test Data - Systems BU, Origin PC"
    
    download_path = '/home/radman/rag-eval-crsr/local_file'
    
    with open(download_path, 'wb') as local_file:
        file = (
            current_session.ctx.web.get_folder_by_server_relative_path(file_url)
            .download_folder(local_file)
            .execute_query()
        )
        print('[OK]: File as successfully been localized')
    

        
        
            
        
    
    
    
        
        
        
        