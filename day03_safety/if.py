# score = 75

# if score >= 80:
#     print("위험 점수입니다")
#     print("관제실에 알림 전송")

# print("이 줄은 항상 실행 / if문이 아님")

# PPE 착용 여부 판별기
# has_helmet = True
# has_vest = False

# if has_helmet:
#     print("헬멧 착용")
# if has_vest:
#     print("조끼 착용")

# score = int(input("점수: "))
# if score >= 70:
#     print(f"위험 {score}")

#  실습.에러 메시지 읽고 고치기

# score = 85
# if score >= 70:
#     print("위험 점수")
# if score >= 50:
#     print("주의 점수")
# if score == 85:
#     print("85점")

# if-else 구문

# has_helmet = False

# if has_helmet:
#     print("헬멧 착용 - 진입 허용")
# else:
#     print("헬멧 미착용 - 진입 차단")

# 실습. 안전/위험 분류기
# (1) 단순 분류

# score = int(input("위험 점수: "))

# if score >= 70:

#  status = "위험"

# else:

#  status = "안전"

# # (2) 메시지도 변수에 담기

# if score >= 70:

#  action = "즉시 조치 필요"

# else:

#  action = "정상 작동 중"

# print(f"[{status}] 점수 {score} - {action}")

# # (3) PPE 착용 분기

# has_helmet = input("헬멧 착용? (y/n): ") == "y"

# if has_helmet:

#  print("헬멧 착용 - 진입 허용")

# else:

#  print("헬멧 미착용 - 진입 차단")

# if-elif-else 구문

# score = 55

# if score >= 70:
#     print("위험")
# elif score >= 50:
#     print("주의")
# elif score >= 30:
#     print("관찰")
# else:
#     print("정상")

# 실습.위험도 등급 분류기

score = int(input("위험 점수: "))

# (1) 등급 분류 : 큰 기준부터 차례로
if score <0:
    print("점수값이 잘못되었습니다")
else:
    if score >= 90:
        grade = "매우위험"
    elif score >= 70:
        grade = "위험"
    elif score >= 50:
        grade = "주의"
    else:
        grade = "정상"

    # (2) 등급별 조치
    if grade == "매우위험":
        action = "작업 중지, 현장 대피"
    elif grade == "위험":
        action = "관리자 즉시 확인"
    elif grade == "주의":
        action = "감시 강화"
    else:
        action = "정상 운영"


    print(f"{score}점 → {grade} / {action}")
# 경계값 69, 70, 71, 49, 50, 89, 90 을 넣어 보고 결과를 적어 보자