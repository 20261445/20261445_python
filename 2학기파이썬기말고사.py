# Python 3.10 이상 / VS Code에서 실행 / tkinter는 기본 포함
import tkinter as tk  # tkinter를 tk로 불러오기
from tkinter import messagebox  # 경고, 안내창용 messagebox 불러오기

MAX_TASKS = 10  # 할 일은 최대 10개로 제한
MAX_LENGTH = 20  # 한 항목은 최대 20자로 제한
tasks = []  # 할 일 내용을 저장할 빈 리스트 생성
done = []  # 완료 여부를 같은 순서로 저장할 빈 리스트 생성

def clean_text(text):  # 입력 글을 정리하는 함수
    return text.strip()  # 앞뒤 공백을 제거한 글 반환

def add_task():  # 'add_task' 함수 정의
    text = clean_text(entry.get())  # 입력창의 글을 읽고 앞뒤 공백 제거
    if text == "":  # 공백 제거 후 빈 입력인지 확인
        messagebox.showwarning("경고", "할 일을 입력하세요.")  # 할 일을 입력하라는 경고 표시
        return  # 빈 항목을 추가하지 않고 중단
    if len(text) > MAX_LENGTH:  # 20자 초과 여부 확인
        messagebox.showinfo("알림", f"할 일은 {MAX_LENGTH}자 이내로 입력하세요.")  # 글자 수 제한 안내
        return  # 글자수 초과로 추가 중단
    if len(tasks) >= MAX_TASKS:  # 등록된 할일이 이미 10개 이상인지 확인
        messagebox.showinfo("알림", f"할 일은 최대 {MAX_TASKS}개까지 가능합니다.")  # 개수 제한 안내
        return  # 목록이 가득 차서 추가 중단
    if text in tasks:  # 같은 할 일이 있는지 확인
        messagebox.showinfo("알림", "이미 같은 할 일이 있습니다.")  # 중복 안내
        return  # 중복 항목 추가 중단
    tasks.append(text)  # 할 일 추가
    done.append(False)  # 새 항목을 미완료로 등록
    entry.delete(0, tk.END)  # 다음 입력을 위해 입력창 비우기
    refresh_list()  # 추가 결과를 화면에 반영

def toggle_done():  # 'toggle_done' 함수 정의
    selected = listbox.curselection()  # 목록에서 선택한 항목의 위치 가져오기
    if not selected:  # 선택한 항목이 없는지 확인
        messagebox.showwarning("경고", "완료할 항목을 선택하세요.")  # 항목을 먼저 선택하라는 경고 표시
        return  # 선택 항목이 없어 상태 변경 중단
    index = selected[0]  # 선택 결과에서 첫번째 인덱스 꺼내기
    done[index] = not done[index]  # 'not'으로 완/미완 상태 뒤집기
    refresh_list()  # 바뀐 상태를 목록과 상태줄에 반영

def delete_task():  # 'delete_task' 함수 정의
    selected = listbox.curselection()  # 목록에서 선택한 항목의 위치 가져오기
    if not selected:  # 선택한 항목이 없는지 확인
        messagebox.showwarning("경고", "삭제할 항목을 선택하세요.")  # 삭제할 항목을 선택하라는 경고 표시
        return  # 선택 항목이 없어 삭제 중단
    index = selected[0]  # 선택 결과에서 삭제할 인덱스 꺼내기
    del tasks[index]  # 해당 위치의 할 일 내용 삭제
    del done[index]  # 같은 위치의 완료 상태도 삭제
    refresh_list()  # 삭제 결과를 목록과 상태줄에 반영

def clear_done():  # 'clear_done' 함수 정의
    i = len(tasks) - 1  # 삭제할 때 항목을 건너뛰지 않게 끝에서 시작
    while i >= 0:  # 첫 항목인 0번까지 반복
        if done[i]:  # 현재 항목이 완료 상태인지 확인
            del tasks[i]  #  완료된 할 일 내용 삭제
            del done[i]  # 같은 위치의 완료 상태도 삭제
        i -= 1  # 삭제 여부와 관계 없이 한 칸 앞으로 이동
    refresh_list()  # 반복이 끝나면 목록과 상태줄 갱신

def count_done():  # 'count_done' 함수 정의
    return done.count(True)  # True의 개수를 세어 반환

def count_pending():  # 'count_pending' 함수 정의
    return len(tasks) - count_done()  # (전체개수 - 완료개수)를 해서 반환

def refresh_list():  # 'refresh_list' 함수 정의
    listbox.delete(0, tk.END)  # 중복 표시를 막기 위해 목록 상자 비우기
    done_count = count_done()  # 완료 개수를 계산해 저장
    for i, task in enumerate(tasks):  # 할 일의 인덱스와 내용을 함께 꺼내며 반복
        mark = "[v]" if done[i] else "[ ]"  # 완료면 [v], 미완료면 [ ] 선택
        listbox.insert(tk.END, f"{mark} {task}")  # 상태 표시와 할 일 내용을 목록 끝에 삽입
    rate = done_count / len(tasks) * 100 if tasks else 0  # 달성률 = 완료 개수 / 전체 개수 * 100, 빈 목록은 0%
    status.config(text=f"전체 {len(tasks)}개 / 완료 {done_count}개 / 미완료 {count_pending()}개 / 달성률 {rate:.0f}%")  # 전체/완료/미완료 개수와 정수%로 달성률 표시

root = tk.Tk()  # 프로그램의 기본 창 생성
root.title("할 일 관리 프로그램")  # 창 제목을 "할 일 관리 프로그램"으로 설정
root.geometry("380x440")  # 창 크기를 380×440픽셀로 설정

title_label = tk.Label(root, text="할 일 목록", font=("맑은 고딕", 14, "bold"))  # 14p, 굵게, 맑은 고딕 폰트로 "할 일 목록" 제목 생성
title_label.pack(pady=8)  # 제목 배치, 위아래 여백 8픽셀

entry = tk.Entry(root, width=30, font=("맑은 고딕", 11))  # 할 일 입력창 생성 (너비 30, 11p, 맑은 고딕 폰트)
entry.pack(pady=4)  # 위아래 여백 4픽셀로 입력창 배치
entry.bind("<Return>", lambda event: add_task())  # 입력창에 Enter를 누를 시 'add_task' 함수 실행

button_frame = tk.Frame(root)  # 버튼을 모아 놓을 프레임 생성
button_frame.pack(pady=4)  # 위아래 여백 4픽셀로 버튼 프레임 배치
tk.Button(button_frame, text="추가", width=8, command=add_task).grid(row=0, column=0, padx=3)  # 첫 줄 첫 칸에 "추가" 버튼 배치 -> 'add_task'
tk.Button(button_frame, text="완료 표시", width=8, command=toggle_done).grid(row=0, column=1, padx=3)  # 첫 줄 둘째 칸에 "완료 표시" 버튼 배치 -> 'toggle_done'
tk.Button(button_frame, text="삭제", width=8, command=delete_task).grid(row=0, column=2, padx=3)  # 첫 줄 셋째 칸에 "삭제" 버튼 배치 -> 'delete_task'
tk.Button(button_frame, text="완료 항목 지우기", width=18, command=clear_done).grid(row=1, column=0, columnspan=3, pady=4)  # 두번째 줄 세 칸에 걸쳐 "완료 항목 지우기" 버튼 배치 -> 'clear_done' 연결

listbox = tk.Listbox(root, width=40, height=12, font=("맑은 고딕", 11))  # 너비 40글자, 높이 12줄로 할 일을 보고 선택할 목록 상자 생성
listbox.pack(pady=6)  # 위아래 여백 6픽셀로 목록 상자 배치

status = tk.Label(root, text="", font=("맑은 고딕", 10))  # 개수와 달성률을 표시할 빈 상태 줄 생성
status.pack(pady=4)  # 위아래 여백 4픽셀로 상태 줄 배치

refresh_list()  # 목록과 상태를 0개, 0%로 초기화
root.mainloop()  # 창을 닫을 때까지 클릭, 키 입력 처리