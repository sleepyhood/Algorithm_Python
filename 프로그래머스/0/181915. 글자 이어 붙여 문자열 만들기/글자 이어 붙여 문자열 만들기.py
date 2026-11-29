def solution(my_string, index_list):
    
    answer = ''
    for e in index_list:
        answer+=my_string[e]
    return answer