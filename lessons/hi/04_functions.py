# पाठ 4: वेरिएंस प्रतिशत के लिए फ़ंक्शन
# फ़ंक्शन कोड का एक नाम वाला हिस्सा है, जिसे अलग-अलग इनपुट के साथ बार-बार इस्तेमाल किया जा सकता है।

print("पाठ 4: वेरिएंस प्रतिशत के लिए फ़ंक्शन")


def variance_pct(actual, budget):
    """असल खर्च बजट से कितना अलग है, बजट के प्रतिशत के रूप में लौटाता है।"""
    if budget == 0:
        return None  # शून्य से भाग नहीं हो सकता, इसलिए कुछ नहीं लौटाएँ
    return (actual - budget) / budget * 100


print("खाने का वेरिएंस %:", round(variance_pct(9200, 8000), 1))
print("आने-जाने का वेरिएंस %:", round(variance_pct(2500, 3000), 1))
print("बिना बजट वाली लाइन:", variance_pct(500, 0))


def is_over(actual, budget, limit_pct):
    """जब खर्च बजट से limit_pct प्रतिशत से ज़्यादा हो, तब True।"""
    v = variance_pct(actual, budget)
    return v is not None and v > limit_pct


limit = 10
print("सीमा %:", limit)
print("खाना सीमा से ऊपर:", is_over(9200, 8000, limit))
print("आना-जाना सीमा से ऊपर:", is_over(2500, 3000, limit))
