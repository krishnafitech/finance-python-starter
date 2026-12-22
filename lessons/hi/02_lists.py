# पाठ 2: लिस्ट और कुल योग
# लिस्ट कई मानों को क्रम से, चौकोर कोष्ठक के अंदर रखती है।

print("पाठ 2: लिस्ट और कुल योग")

monthly_sales = [120000, 135000, 128000, 142000, 150000, 138000]
print("हर महीने की बिक्री:", monthly_sales)

# sum() सभी मान जोड़ता है। len() मानों की गिनती करता है।
total = sum(monthly_sales)
average = total / len(monthly_sales)
print("कुल बिक्री:", total)
print("प्रति माह औसत:", round(average, 2))
print("सबसे ज़्यादा बिक्री:", max(monthly_sales))
print("सबसे कम बिक्री:", min(monthly_sales))

# for लूप हर मान पर बारी-बारी से जाता है। यहाँ यह चलता हुआ योग बनाता है।
running = 0
for amount in monthly_sales:
    running = running + amount
    print("चलता हुआ योग:", running)
