class VectorNd :

    def __init__ (self, *args) :
        self.coords = args

    def __add__ (self, other : 'VectorNd'):                #сложение векторов
        if (len(self.coords) > len(other.coords)):
            while len(self.coords) > len(other.coords):
                other.coords += (0, )
        if (len(self.coords) < len(other.coords)):
            while len(self.coords) < len(other.coords):
                self.coords += (0, )                        #дополняем до нужной размерности
        l = ()
        for i in range(0, len(self.coords)):
            l += (self.coords[i] + other.coords[i], )   #почленно складываем координаты и добовляем в кортеж
        return VectorNd(*l)                             #звездочка перед кортежем чтобы от кортежа перейти просто к упорядоченным аргументам
    
    def __sub__ (self, other : 'VectorNd'):                 #разность векторов
        if (len(self.coords) > len(other.coords)):
            while len(self.coords) > len(other.coords):
                other.coords += (0, )
        if (len(self.coords) < len(other.coords)):
            while len(self.coords) < len(other.coords):
                self.coords += (0, )
        l = ()
        for i in range(0, len(self.coords)):
            l += (self.coords[i] - other.coords[i], )
        return VectorNd(*l)
    
    def __mul__(self, alpha : float) :           #умножение вектора слева на число
        l = ()
        for i in range(0, len(self.coords)):
            l += (self.coords[i] * alpha, )
        return VectorNd(*l)
    
    def __rmul__(self, alpha : float) :         #умножение вектора справа на число
        l = ()
        for i in range(0, len(self.coords)):
            l += (self.coords[i] * alpha, )
        return VectorNd(*l)
    
    def __str__(self) :              #перевод обьекта в строчный тип
        return f"{self.coords}"
    
    def __truediv__(self, alpha : float):       #деление вектора на число
        l = ()
        for i in range(0, len(self.coords)):
            l += (self.coords[i] / alpha, )
        return VectorNd(*l)
    
    def __neg__(self):                          #вектор обратный к заданному
        l = ()
        for i in range(0, len(self.coords)):
            l += (self.coords[i] * (-1), )
        return VectorNd(*l)         
     
    def __abs__(self):                          #модуль вектора(его длина)
        l = 0
        for i in range(0, len(self.coords)):
            l += self.coords[i] ** 2
        return l ** 0.5   
    
    def __eq__(self, other : 'VectorNd') :                  #равенство векторов
        if (len(self.coords) > len(other.coords)):
            while len(self.coords) > len(other.coords):
                other.coords += (0, )
        if (len(self.coords) < len(other.coords)):
            while len(self.coords) < len(other.coords):
                self.coords += (0, )
        if (self.coords == other.coords):
            return True
        return False
    
    def __ne__(self, other : 'VectorNd') :                  #неравенство векторов
        if (len(self.coords) > len(other.coords)):
            while len(self.coords) > len(other.coords):
                other.coords += (0, )
        if (len(self.coords) < len(other.coords)):
            while len(self.coords) < len(other.coords):
                self.coords += (0, )
        if (self.coords != other.coords) :
            return True
        return False
    
    def __hash__(self):                         #хешироование вектора
        l = ""
        for i in range(0, len(self.coords)):
            l += str(self.coords[i]) + ' '         
        return hash(l)

    def __len__(self):              #размерность вектора
        return len(self.coords)
    
    def __getitem__(self, key : int):   #обращение к key-той координате вектора
        return self.coords[key]
        
    def __iter__(self):
        return iter(self.coords)

    def __repr__(self):                                                 #пишем repr
        l = "VectorNd("
        for i in range(0, len(self.coords)):
            l += 'x' + str(i + 1) + '=' + str(self.coords[i]) + ', ' 
        return l + ")"
    
    def __del__(self):                      #деструктор
        print(f"Deleted {self.coords}")
    
    def dot(self, alpha : float):               #опять умножение на число
        l = ()
        for i in range(0, len(self.coords)):
            l += (self.coords[i] * alpha, )
        return VectorNd(*l)
    
    def length(self):                           #опять длина вектора
        l = 0
        for i in range(0, len(self.coords)):
            l += self.coords[i] ** 2
        return l ** 0.5   
    
    def norm(self):                                 #вывод нормализированного вектора
        l = ()
        for i in range(0, len(self.coords)):
            l += (self.coords[i] / self.length(), )
        return VectorNd(*l)
