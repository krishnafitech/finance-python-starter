# पाठ 1: पैसों के साथ वेरिएबल और गणित
# वेरिएबल एक नाम है जिसमें कोई मान रखा जाता है। यहाँ सभी रकम रुपये में हैं।

print("पाठ 1: पैसों के साथ वेरिएबल और गणित")

salary = 50000  # महीने की तनख्वाह
rent = 15000
food = 8000
transport = 3000

# सारे खर्च जोड़ें, फिर उन्हें तनख्वाह में से घटाएँ
expenses = rent + food + transport
savings = salary - expenses
print("कुल खर्च:", expenses)
print("बचत:", savings)

# बचत दर, तनख्वाह के प्रतिशत के रूप में
savings_rate = savings / salary * 100
print("बचत दर %:", round(savings_rate, 1))

# खरीद पर टैक्स। round() दशमलव के बाद दो अंक रखता है।
price = 1200
tax_rate = 0.18
tax = price * tax_rate
print("टैक्स:", round(tax, 2))
print("टैक्स सहित कीमत:", round(price + tax, 2))
