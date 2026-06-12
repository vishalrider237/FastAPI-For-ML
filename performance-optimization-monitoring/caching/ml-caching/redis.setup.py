import redis
r=redis.Redis(host='localhost',port=6379,db=0)#connect to redis server
try:
    if r.ping():
        print('Connected to Redis!!')
except redis.ConnectionError:
    print('Redis connection failed')

#for testing we are setting and getting the value
r.set('framework','FastAPI')
value=r.get('framework')
print(f'stored value for framework: {value.decode()}')

