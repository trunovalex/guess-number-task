"""Игра угадай число - улучшенная версия"""

import numpy as np

def smart_predict(number: int = 1) -> int:
    """Угадываем число бинарным поиском за менее чем 20 попыток"""
    count = 0
    low, high = 1, 100
    
    while low <= high:
        count += 1
        predict = (low + high) // 2
        
        if predict == number:
            return count
        elif predict < number:
            low = predict + 1
        else:
            high = predict - 1
    
    return count

def score_game(predict_func) -> int:
    """Оценка эффективности алгоритма"""
    np.random.seed(42)
    random_array = np.random.randint(1, 101, size=1000)
    counts = [predict_func(num) for num in random_array]
    
    score = int(np.mean(counts))
    print(f"Алгоритм угадывает число в среднем за: {score} попыток")
if __name__ == "__main__":
    score_game(smart_predict)