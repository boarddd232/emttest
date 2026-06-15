def prime(max):
    for i in range(2, max):
        is_prime = False
        
        for j in range(2, i):
            
            if i % j == 0:
                is_prime = True
                break
        
        if not is_prime:
            yield i
            
                
                
            
            
            
print(list(prime(1000))) 