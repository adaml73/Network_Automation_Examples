Weird one here, 

Basically this was a hack. 
A vendor ansible collection did not have a module for a configuration item I needed to change, in this specific example I needed to add custom static routes. 
I considered branching off the collection and writing a new module, but ran into time issues and just wanted an up and running playbook so it could be handed off for a pending implementation. 
(I also ran into some issues making calls to change this specific configuration item. I've been able to use the API in the past with no issues. Will need to dig deeper if I do actually decide to fork the project and draft new modules)


The solution I arrived at was to toss together a python script that would SSH into the target box and directly via the CLI add local host routes. 




the task in the playbook below would use the local command ansible fuction to call a script that lived in the same directory as the playbook. 
variables where passed much like how they would be with any other task

```yaml
    - name: run python script
      ansible.builtin.command: python script.py -h "{{host}}" -u "{{User}}" -p "{{Password}}"
      delegate_to: localhost
```


the python script would ingest these variables with the argparse library

```python
import argparse

 

parser = argparse.ArgumentParser()
parser.add_argument('-h', dest='host')
parser.add_argument('-u', dest='username')
parser.add_argument('-p', dest='password')
args = parser.parse_args()

 

#from here you can either call them directly, or assign them as variables
#example
username = args.username
```