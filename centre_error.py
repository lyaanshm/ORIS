class CentreError(Exception): #[R8] Exception handling  #[R1] Classes & objects #[R5] Inheritance 

    """Base exception for ORIS centre operations.""" #[R10] Code organisation 


    def __init__(self, message):#[R2] Constructors & state 
        super().__init__(message)


class ValidateError(CentreError):#[R8] Exception handling  #[R1] Classes & objects #[R5] Inheritance 

    """Raised when input validation fails.""" #[R10] Code organisation 


    def __init__(self, message):#[R2] Constructors & state 
        super().__init__(message)


class AccessDenied(CentreError):#[R8] Exception handling  #[R1] Classes & objects #[R5] Inheritance 

    """Raised when an action is not permitted.""" #[R10] Code organisation 


    def __init__(self, message):#[R2] Constructors & state 
        super().__init__(message)


class CapacityError(CentreError):#[R8] Exception handling  #[R1] Classes & objects  #[R5] Inheritance 

    """Raised when capacity limits are exceeded.""" #[R10] Code organisation 


    def __init__(self, message):#[R2] Constructors & state 
        super().__init__(message)