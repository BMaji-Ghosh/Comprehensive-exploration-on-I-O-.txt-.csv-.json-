Input_filename='country_info.txt'

countries={}

with open(Input_filename,"r") as Country_file:
        #simplest way to remove the first line of headers is to give a readline.
        Country_file.readline()
        for row in Country_file:
                
                data=row.strip().split('|')
                country,capital,code,code3,dialing,timezone,currency=data
                #print(country,capital,code,code3,dialing,timezone,currency,sep='\n\t') 
                country_dict={
                        'Name': country,
                        'capital':capital,
                        'code':code,
                        'code3':code3,
                        'dialing':dialing,
                        'timezone':timezone,
                        'currency':currency
                }
              
                countries[country.casefold()]=country_dict
                countries[code.casefold()]=country_dict

        print(countries,end='\n')
        
               


# while True:
#         chosen_country=input(print("Please enter the name of the country")).casefold()
#         if chosen_country in countries:
#                 country_data=countries[chosen_country]
#                 print(country_data)
#                 print(f"The capital of {chosen_country} is {country_data['capital']}")
#         elif chosen_country=="quit":
#                 break

