import numpy as np

# Category	      dtypes	                       Notes
#----------------------------------------------------------------------
# Signed int	int8, int16, int32, int64	     number = bits
# Unsigned int	uint8, uint16, uint32, uint64	 no negatives
# Float	        float16, float32, float64	    float64 is the default
# Complex	    complex64, complex128	
# Boolean	    bool_	                         True/False
# String	    str_ (U)	                    fixed-length unicode
# Object	    object_	                        any Python object
# Datetime	    datetime64,timedelta64	

a = np.array([1, 2, 3])
a.dtype             # int64 (platform dependent; may be int32 on Windows)
np.iinfo(np.int8)   # min=-128, max=127
np.finfo(np.float32)  # precision and range info
#Why dtype matters: memory (a float32 array uses half of a float64 one) and speed. 
#This is why deep learning often uses float32, and images use uint8 (0 to 255).

np.array([1, 2, 3], dtype=np.float32)
a.itemsize   # bytes per element
a.nbytes     # total bytes

# astype converts an array to another dtype and returns a new copy.
# The original is unchanged.
a = np.array([1.7, 2.9, -3.5])
a.astype(int)        # [ 1  2 -3]   truncates toward zero, does not round!
np.round(a).astype(int)   # [ 2  3 -4]   round first if that is what you want
a.astype(str)        # ['1.7' '2.9' '-3.5']
np.array(['1', '2']).astype(int)   # [1 2]
a.astype(bool)       # [ True  True  True]  (0 is False, everything else True)

# When you mix dtypes in one operation or one array,
# NumPy converts to the smallest type that can hold both.
np.array([1, 2.5])        # [1.  2.5]  int promoted to float
np.array([1, 'a'])        # ['1' 'a']  everything becomes string
np.array([True, 2])       # [1 2]      bool becomes int
np.array([1, 2]) + np.array([1.5, 2.5])   # int + float -> float64
np.int8(5) + np.int16(5)                  # -> int16
np.int32(5) + np.float32(1)               # -> float64

# Rough hierarchy: bool → int → float → complex.
# np.result_type(np.int32, np.float32) shows what NumPy will choose. 
# Use np.promote_types for the same idea between two types.


#An integer dtype has a fixed range.
#Going past it wraps around silently with no error for arrays.
a = np.array([250], dtype=np.uint8)
a + 10                 # [4]   (260 wraps around to 4)
b = np.array([127], dtype=np.int8)
b + 1                  # [-128]  wraps to the negative side