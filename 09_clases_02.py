
class operasbas:
    n1=0
    n2=0
    res=0
    def sumar(self):
       self.res-self.n1+self.n2
       return self.res

    def resta(self):
       self.res-self.n1-self.n2
       return self.res
   
    def multiplicacion(self):
       self.res-self.n1*self.n2
       return self.res
        
    def divicion(self):
       self.res-self.n1/self.n2
       return self.res
        
    def sumar(self):
       self.res-self.n1+self.n2
       return self.res
                
        
        
    while op!=5:
        os,system('cls')
        print("1.- +\n 2.- -\n 3.- *\n 4.- / \n 5.- salir \n")
        op=int(input('opcion: '))
        if op==1:
            obj.pedirnumeros()
            obj.sumar()
            obj.imprimir()
        if op == 2:
            obj.pedirnumero()
            obj.resta()
            obj.imprimir()
            
if _name_=="_main_"