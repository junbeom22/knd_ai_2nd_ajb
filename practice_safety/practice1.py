#  Step1
ppe = 10
edu = 20
c = 30
d = 40
e = 50

# #  Step2
total = (ppe + edu + c + d + e)
average = total / 5
percentage = (average / 100) * 100

print(f"총점 : {total}")
print(f"평균 : {average}")
print(f"백분율 : {percentage}%")

#  Step3
weighed_total = (ppe * 1.5) + (edu * 1.2) + c + d + e # 가중치 : weighed_total
weighed_average = weighed_total / 5
weighed_percentage = (weighed_average / 100) * 100

print(f"가중치 점수 : {weighed_total}")

#  Step4
violation = int(input("위반 점수를 입력하세요 : "))
penalty = 5

total_penalty = violation * penalty
final_score = weighed_total - total_penalty

print(f"감점 점수 : {total_penalty:.2f}점")
print(f"최종 점수 : {final_score:.2f}점")