# Abstraction

# Reduce complexity by hiding unneccessary details.

class EmailService:
    
    def _connect(self):
        print("Connecting to email server")
        
    def _authenticate(self):
        print("Authenticating...")
        
    def send_email(self):
        self._connect()
        self._authenticate
        print("Sending email...")
        self._disconnect()
                                
    def _disconnect(Self):
        print("disconnecting from email server")
        

email = EmailService()
email.send_email()

