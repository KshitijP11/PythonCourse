#088d1305e7469f4ba449dfbfc6fdf524
import requests
repsonse = requests.get('https://api.weatherapi.com/v1/current.json?key=911b5d2bdae44f03b74102635262511&q=Bengaluru&aqi=yes')
json=repsonse.json()
print(json)



temp = json['current'].get('temp_c')
print('The current temperature in Bengaluru is:',temp)
condition_W=json['current'].get('condition')
print('The current condition in Bengaluru is:',condition_W['text'])

