class Kangaroo:

    def __init__(self, name, contents=None):
        self.name = name
        if contents is None:
            self.contents = []
        else:
            self.contents = contents

    def __str__(self):
        t = [self.name + ' has pouch contents:']
        for obj in self.contents:
            s = '    ' + repr(obj)
            t.append(s)
        return '\n'.join(t)

    def put_in_pouch(self, item):
        self.contents.append(item)


kanga = Kangaroo('Kanga')
roo = Kangaroo('Roo')

kanga.put_in_pouch('wallet')
kanga.put_in_pouch('car keys')
kanga.put_in_pouch(roo)

print(kanga)
print("\n---")
print(roo)
