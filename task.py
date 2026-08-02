import pandas as pd

# قراءة ملف السجلات
firewall = pd.read_csv("firewall_logs.csv")

# استخراج عنوان IP الذي استهلك أكبر كمية من البيانات
largest = firewall.loc[firewall["Data_Transferred"].idxmax()]

print("IP الذي استهلك أكبر كمية من البيانات:")
print(largest["IP"])
print("Data Transferred:", largest["Data_Transferred"])

# حساب المتوسط والانحراف المعياري
average = firewall["Failed_Logins"].mean()
deviation = firewall["Failed_Logins"].std()

print("\nMean:", average)
print("Standard Deviation:", deviation)

# استخراج أحداث Malware
malware = firewall[firewall["Event_Type"] == "Malware"]

# حفظ النتائج في ملف جديد
malware.to_csv("malware_events.csv", index=False)

print("\nتم حفظ أحداث Malware في ملف malware_events.csv")