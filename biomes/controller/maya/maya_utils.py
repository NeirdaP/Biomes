import maya.cmds as cmds


class Error(Exception):
    pass


class MayaDag(str):
    """
    Represents a maya dag or attribute path.

        grp = MayaDag.selected()[0]
        loc = grp+'_left
        cam = loc | 'CamLeft'
        maya.cmds.getAttr( cam.visiblity )

    The instances are really subclasses of string so you can
    use them against the maya commands:

        maya.cmds.ls(cam, long=True)

    Note that the method and attributes prevail on the maya attribute
    representation. This means:
        - cam.long is the 'long' method of Ent, not an Ent('CamLeft.long')

        cam.startswith
        is the 'startswith' method of the string, not an Ent('CamLeft.startswith')

    To create such Ent, you must use the __call__ method:
        cam('startswith)

    Also, maya path for attribute starting with '_' must be constructed
    with the __call__ method.
    """
    _SEP = "|"

    @classmethod
    def selected(cls, long=True):
        import maya.cmds as cmds
        return [cls(path) for path in cmds.ls(sl=True, long=long)]

    def __new__(cls, name):
        if isinstance(name, cls):
            return name
        maya_dag = str.__new__(cls, name.__str__())
        return maya_dag

    def __getattribute__(self, name):
        try:
            return super(MayaDag, self).__getattribute__(name)
        except AttributeError:
            if name.startswith('_'):
                raise
            return self.__class__('.'.join((self, name)))

    def __getitem__(self, i):
        return self.names()[i]

    def __getslice__(self, i, j):
        return self.names()[i:j]

    def __call__(self, name):
        return getattr(self, name)

    def __or__(self, name):
        if name == '..':
            return self.parent()
        return self.__class__(self._SEP.join((self, name)))

    def __ror__(self, parent):
        if self == '..':
            return self.__class__(parent).parent()
        return self.__class__(self._SEP.join((parent, self)))

    def __add__(self, suffix):
        return self.__class__('%s%s' % (self, suffix))

    def parent(self):
        if '|' not in self:
            return self.__class__('')
        return self.__class__(self._SEP.join(self.names()[:-1]))

    def names(self):
        return [self.__class__(name) for name in self.split(self._SEP)]

    def long(self):
        import maya.cmds  # @UnresolvedImport
        if self.startswith(self._SEP):
            return self
        return self.__class__(maya.cmds.ls(str(self), long=True)[0])

    def exists(self):
        import maya.cmds
        return maya.cmds.objExists(self)

    def is_group(self):
        import maya.cmds
        return (
                maya.cmds.nodeType(self) == 'transform'
                and
                maya.cmds.listRelatives(self, shapes=True) is None
        )

    def has_children(self):
        import maya.cmds  # @UnresolvedImport
        return maya.cmds.listRelatives(self, children=True) is not None

    def iter_children(self, fullPath=True):
        import maya.cmds  # @UnresolvedImport
        children = maya.cmds.listRelatives(self, children=True, fullPath=fullPath)
        if children is None:
            return
        for c in children:
            yield self.__class__(c)

    def namespace(self):
        """
        Returns the namespace of this dag object.
        """
        try:
            namespace, _name = self[-1].rsplit(":", 1)
        except ValueError:
            return ""
        return namespace

    def set_namespace(self, namespace):
        """
        Returns a new MayaDag with the given namespace set on each name
        of this path.
        """
        ret = []
        for name in self.names():
            this = name
            if name:
                this = this.rsplit(':', 1)[-1]
                this = namespace and namespace + ':' + this or this
            ret.append(this)
        return self.__class__(self._SEP.join(ret))


MayaDag.WORLD = MayaDag("")


def get_all_parents(path_list):
    """
    Returns a list of all the parents seen the
    given path list, excluding the given paths.

    The return list will have duplicates if some
    of the given paths have a common parent.

    NB: You need to know if you want to use this
    on short names or long names!!!
    """
    sep = MayaDag._SEP
    parent = lambda x: x.rsplit(sep, 1)[0]
    ret = [parent(p) for p in path_list if sep in p]
    ret = [p for p in ret if p]
    if ret:
        ret.extend(get_all_parents(ret))
    return ret


def import_file(file_path, group=None):
    group_reference = False
    if group:
        group_reference = True
    return cmds.file(file_path, i=True, gr=group_reference, gn=group)


def get_maya_version():
    return cmds.about(v=True)


def load_plugin(name):
    cmds.loadPlugin(name)


def make_object_path_unique(object_path):
    """
    Makes the given dag path unique
    If a corresponding mesh exists at that location, renames it and redo the process
    :param str object_path: object dag path
    :return: new object path
    :rtype: str
    """
    import re
    if not cmds.objExists(object_path):
        return object_path

    parent_path = object_path.split("|")[:-1]
    base_name = object_path.split("|")[-1]
    regex = r"(\w+)(\d*)$"
    match = re.match(regex, base_name)
    start_string = match.group(1)
    last_int = match.group(2)
    if not last_int:
        last_int = 0
    else:
        last_int = int(last_int)
    last_int += 1
    new_base_name = start_string + str(last_int)
    object_path = "|".join(parent_path) + "|" + new_base_name
    return make_object_path_unique(object_path)


def ensure_group_exists(group_path):

    group = MayaDag(group_path)

    if not group.exists():
        root = group[1]  # first one is '' (the world)
        if not root.exists():
            cmds.group(name=root, world=True, empty=True)
        parent = root
        path = parent
        for name in group[2:]:
            path = parent | name
            if not path.exists():
                cmds.group(name=path[-1], parent=parent, empty=True)
            parent = path
        while path:
            for attr in ('tx', 'ty', 'tz', 'rx', 'ry', 'rz', 'sx', 'sy', 'sz'):
                cmds.setAttr(path + '.' + attr, lock=True)
            path = path.parent()

