#!/usr/bin/env python
# coding: utf-8

# # Lambda Functions in Python
# In Python, a lambda function is a small anonymous function without a name. It is defined using the lambda keyword and has the following syntax:

# In[ ]:


lambda arguments: expression


# Lambda functions are often used in situations where a small function is required for a short period of time. They are commonly used as arguments to higher-order functions, such as map, filter, and reduce.
# 
# Here is an example of how to use a lambda function:

# In[30]:


def double(x):
    return x*2
print(double(5))


# In[33]:


#USing Lambda Function
double = lambda x: x*2
print(double(5))


# In[34]:


cube = lambda x : x*x*x
print(cube(5))


# Lambda functions can have multiple arguments, just like regular functions. Here is an example of a lambda function with multiple arguments:

# In[37]:


avg = lambda x, y, z : ( x + y + z)/3
print(avg(5,5,5))


# In[ ]:





# In[ ]:





# In[ ]:





# In[ ]:





# In[ ]:





# In[ ]:





# In[ ]:




