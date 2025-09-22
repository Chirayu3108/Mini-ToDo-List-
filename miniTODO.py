class Task:
  def __init__(self,discription, taskID):
    self.discription = discription
    self.done = False
    self.taskID = taskID

class ToDo:
  def __init__(self):
    self.task = []
    self.next_id = 1

  def add_task(self):
    x = input("Enter new task: ")
    new_task = Task(x, self.next_id)
    self.task.append(new_task)
    print(f'{self.next_id}.Task has been added to the list')
    self.view_all()
    self.next_id += 1

  def remove_task(self):
    self.view_all()
    try:
      x = int(input("Enter task number: "))
    except ValueError:
      print('Invalid Number')
      return

    for task in self.task:
      if task.taskID == x:
        self.task.remove(task)
        print(f'Task {x} has been removed')
        return
    print('no task found')


  def view_all(self):
    if not self.task:
      print('No tasks yet')
    else:
      print("\nYour Tasks:")
      for task in self.task:
        status = "✅" if task.done else "❌"
        print(f"{task.taskID}. {task.discription} [{status}]")

  def mark_task_done(self):
    self.view_all()
    try:
        x = int(input("Enter task number to mark as done: "))
    except ValueError:
        print("Invalid number!")
        return
    for task in self.task:
        if task.taskID == x:
            task.done = True
            print(f"Task {x} marked as ✅ DONE!")
            return
    print(f"No task found with number {x}.")

  def EXIT(self):
    print("Exiting........BYE BYE")

things = ['1.Add', '2.Remove', '3.Status Done', '4.View All', '5.Exit']
for i in things:
  print(i)

toDo = ToDo()
while True:
  x = int(input('Enter Task Number: '))
  if x == 1:
    toDo.add_task()
  elif x == 2:
    toDo.remove_task()
  elif x == 3:
    toDo.mark_task_done()
  elif x == 4:
    toDo.view_all()
  elif x == 5:
    toDo.EXIT()
    break
  else:
      print('invalid output')
    