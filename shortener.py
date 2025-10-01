import uuid
import getpass

links = []

class ShortenedLink():
    def __init__(self,id, long_link, short_link, custom_comb, password, limit):
        self.id = id
        self.long_link = long_link
        self.short_link = short_link
        self.custom_comb = custom_comb
        self.password = password
        self.limit = limit
        self.uses = 0
        
    def print_info(self) -> str:
        print()
        print("----------------------------------------------------------------")
        print(f"ID: {self.id}")
        print(f"Original link: {self.long_link}")
        print(f"Short link: {self.short_link}")
        print(f"Custom combination: {self.custom_comb}")
        print("Password:", "*" * len(self.password) if password else None)
        print(f"Limit: {self.limit}")
        print(f"Uses: {self.uses}")
        print("----------------------------------------------------------------")
        print()
        
def shorten_link(link: str, custom: bool, has_password: bool, has_limit: bool) -> object:
    link = link.strip().lower()
    
    combination = ""
    password = None
    limit = None

    if custom is True:
        custom_input = input("Enter the custom name for your link: ").lower().strip()
        
        if custom_input:
            combination = custom_input
        else:
            print("[Warning] Empty custom link provided. Generating random code.")
            combination = uuid.uuid4().hex[:16] 
    else:
        combination = uuid.uuid4().hex[:16] 
    
    if has_password is True:
        password = getpass.getpass("Enter link password: ")
    
    if has_limit is True:
        try:
            limit = int(input("Enter the max uses of your link: "))
        except ValueError:
            print("[Warning] Invalid number entered for limit. Setting limit to None.")
            limit = None

    shortened_link = "https://your-console-shortener/" + combination
    
    new_shortened_link = None
    
    try:
        new_shortened_link = ShortenedLink(
            id = uuid.uuid4().hex[:8],
            long_link=link, 
            short_link=shortened_link, 
            custom_comb=combination, 
            password=password, 
            limit = limit
        )
        links.append(new_shortened_link)
    except Exception as error:
        print(f"An error occured: {error}")
        return None
    
    if new_shortened_link:
        new_shortened_link.print_info()
            
    return new_shortened_link
    
def print_start_instructions() -> str:
    print()
    print("\033[92mEnter action:\033[0m")
    print("----------------------------")
    print("\033[92m1. Shorten Link\033[0m")
    print("\033[92m2. View all available links\033[0m")
    print("\033[92m3. Lookup link\033[0m")
    print("\033[92m4. Acess link\033[0m")
    print("----------------------------")
    
while True:
    print_start_instructions()
    user_action = input().strip().lower()
    
    if user_action == "1":
        print()
        link = input("Enter the link: ").strip().lower()
        password = input("Password (True/False): ").strip().lower() == "true"
        custom = input("Custom url (True/False): ").strip().lower() == "true"
        limit = input("Limit (True/False): ").strip().lower() == "true"
        
        shorten_link(link = link, custom= custom, has_limit= limit, has_password= password)
    elif user_action == "2":
        if links:
            for link in links:
                link.print_info()
        else:
            print("No links available. Please start adding some.")
    elif user_action == "3":
        sub_action = input("\033[92mChoose the next action: 1. Check by id | 2. Check by url: \033[0m").strip()
        
        if sub_action == "1":
            matches = [link for link in links if link.id == input("Enter id: ").strip()]
            for match in matches:
                if match.password:
                    correct = False
                    while correct == False:
                        user_password = getpass.getpass("Enter link password (type exit to stop): ")
                        if user_password.strip() == match.password:
                            match.print_info()
                            correct = True
                        elif user_password.lower().strip() == "exit":
                            break
                        else:
                            print("\033[91mIncorrect password, try again!\033[0m")
        
        elif sub_action == "2":
            matches = [link for link in links if link.long_link == input("Enter long_link: ").strip().lower()]
            if matches:
                print(f"{len(matches)} match(es) found!")
                for match in matches:
                    match.print_info()
                    
    elif user_action == "4":
        sub_action = input("\033[92mChoose the next action: 1. Access by id | 2. Access by short url: \033[0m").strip().lower()
        
        if sub_action == "1":
            user_input_id = input("Waiting for ID: ").strip()
            matches = [link for link in links if link.id == user_input_id]
            
            if matches:
                for match in matches:
                    if match.uses >= match.limit:
                        print("\033[91mThe link has already reached its maximum uses!\033[0m")
                        break
                    
                    if match.password:
                        correct = False
                        while correct == False:
                            user_password = getpass.getpass("Enter link password (type exit to stop): ")
                            if user_password.strip() == match.password:
                                match.print_info()
                                correct = True
                            elif user_password.lower().strip() == "exit":
                                break
                            else:
                                print("\033[91mIncorrect password, try again!\033[0m")
                        
                    match.uses += 1
                    match.print_info()
            else:
                print("\033[91mPlease select one of the 2 actions!\033[0m")
        elif sub_action == "2":
            matches = [link for link in links if link.short_link == input("Waiting for short url: ").strip().lower()]
            if matches:
                for match in matches:
                    if match.uses >= match.limit:
                        print("\033The link has already reached its maximum uses!\033[0m")
                        break
                    match.uses += 1
                    print(f"Original link: {link.long_link}")
        else:
            print("\033[91mIncorrect password, try again!\033[0m")
    else:
        print("\033[91mAn error has occured! Please try again.\033[0m")