from Classifiers.departments import Department

class Key:

    def __init__(self):
        
        self.DEPARTMENT = Department
        
        
    def decrypt(self, api_key: str):
        
        features = api_key.split('-')
        
        match features[1]:
            case 'admin':
                features[1] = 'high'
                
            case 'user':
                features[1] = 'mid'
                
            case 'observer':
                features[1] = 'low'
        
        
        
        
        
        try:
            if features[1] == 'high' or features[1] == 'mid' or features[1] == 'low':
                pass
            
            else:
                raise Exception(f'===================================================\nUser Role Not Configured Correctly, Check API key. \nInputted Role: {features[1]}\nFalling back to lowest role\n===================================================')
        
        except Exception as e:
            print(e)
            features[1] = 'low'    
        
        
        return features[0], features[1]
        