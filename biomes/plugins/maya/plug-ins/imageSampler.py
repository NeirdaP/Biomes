# imageSampler.py
#   Sample image RBGA values to use with bifrost
#   Check example scene for setup and usage

from PySide2.QtGui import QImage, QColorSpace
from PySide2.QtCore import QThread

import maya.OpenMaya as om
import maya.OpenMayaMPx as mpx
from maya import mel, cmds as mc

import json, sys, time, os

path = mel.eval('getenv "MAYA_APP_DIR"') + '/plug-ins'
var = mel.eval('getenv "XBMLANGPATH"') + ';'
if not path in var:
    mel.eval('putenv "XBMLANGPATH" "' + var + path + '"')

# Define sampler function
def sampleImage(args):
    smplr = SamplerData()

    smplr.img = QImage(args[1])
    if int(args[2]):
        smplr.img.setColorSpace(QColorSpace(QColorSpace.SRgb))
        smplr.img.convertToColorSpace(QColorSpace(QColorSpace.SRgbLinear))
    smplr.precise = int(args[3])
    smplr.coords = json.loads(args[4])
    smplr.sampleCount = len(smplr.coords) / 2
    smplr.MArray.setLength(int(smplr.sampleCount*4))

    numThreads = int(smplr.sampleCount/smplr.chunkLen)
    threads = []

    # start threads
    for x in range(numThreads):
        thread = SamplerThread(x, smplr)
        threads.append(thread)
        thread.start()

    # start leftovers thread
    thread = SamplerThread(numThreads, smplr, last=True)
    threads.append(thread)
    thread.start()

    # wait for threads
    for thread in threads:
        thread.wait()

    smplr.MArray.append(smplr.precise)

    return smplr.MArray


class SamplerData():
    sampleCount = 0
    chunkLen = 300
    coords = []
    img = None
    precise = False
    MArray = om.MDoubleArray()


class SamplerThread(QThread):
    def __init__(self, id, smplr, last=False):
        super(self.__class__, self).__init__()
        self.smplr = smplr
        self.last = last

        self.startId = id * self.smplr.chunkLen

        if last:
            self.endId = self.smplr.sampleCount
        else:
            self.endId = self.startId + self.smplr.chunkLen

    def run(self):
        for x in range(int(self.startId), int(self.endId)):
            u = self.smplr.coords[x]/10000.0 * self.smplr.img.width()
            v = self.smplr.coords[int(x+self.smplr.sampleCount)]/10000.0 * self.smplr.img.height()

            # Sample colors as floating point or 8bit
            if self.smplr.precise:
                rgba = self.smplr.img.pixelColor(u, v).getRgbF()


            else:
                argb = self.smplr.img.pixel(u, v)
                b = argb & 255
                g = (argb >> 8) & 255
                r = (argb >> 16) & 255
                a = (argb >> 24) & 255
                rgba = (r, g, b, a)

            slot = x*4

            self.smplr.MArray.set(rgba[0], slot)
            self.smplr.MArray.set(rgba[1], slot+1)
            self.smplr.MArray.set(rgba[2], slot+2)
            self.smplr.MArray.set(rgba[3], slot+3)

# #####################################################################################################################


# Maya Plugin
nodeName = "imageSampler"
nodeId = om.MTypeId(0xde503f)


class imageSampler(mpx.MPxNode):

    inArgs = om.MObject()
    outData = om.MObject()

    def __init__(self):
        mpx.MPxNode.__init__(self)

    def compute(self, plug, dataBlock):
        if plug == imageSampler.outData:
            dhSampleCoords = dataBlock.inputArrayValue(imageSampler.inArgs)

            # expecting evaluate, path, convert, precise, coords
            argCount = 5

            # skip if arguments missing
            if dhSampleCoords.elementCount() < argCount:
                dataBlock.setClean(plug)
                return

            # first is 'evaluate' and needs to be int
            args = [int(dhSampleCoords.inputValue().asString())]
            for x in range(argCount-1):
                dhSampleCoords.next()
                args.append(dhSampleCoords.inputValue().asString())

            # skip if evalaute is off or path is not file
            if not args[0] or not os.path.isfile(args[1]):
                dataBlock.setClean(plug)
                return

            # sample
            MArray = sampleImage(args)

            # output data
            dhData = dataBlock.outputValue(imageSampler.outData)
            outDFnObj = om.MFnDoubleArrayData().create(MArray)
            dhData.setMObject(outDFnObj)

            dataBlock.setClean(plug)
        else:
            return om.kUnknownParameter

def nodeCreator():
    return mpx.asMPxPtr(imageSampler())

def nodeInitializer():
    mFnAttr = om.MFnTypedAttribute()

    imageSampler.inArgs = mFnAttr.create('arguments', 'args', om.MFnData.kString)
    mFnAttr.setReadable(False)
    mFnAttr.setWritable(True)
    mFnAttr.setArray(True)
    mFnAttr.setStorable(True)
    imageSampler.addAttribute(imageSampler.inArgs)

    imageSampler.outData = mFnAttr.create('sampleData', 'sd', om.MFnData.kDoubleArray)
    mFnAttr.setReadable(True)
    mFnAttr.setWritable(False)
    mFnAttr.setCached(True)
    mFnAttr.setStorable(True)
    imageSampler.addAttribute(imageSampler.outData)

    imageSampler.attributeAffects(imageSampler.inArgs, imageSampler.outData)


def initializePlugin(mobject):
    mplugin = mpx.MFnPlugin(mobject, "HeydoubleU", "2.1", "Any")
    try:
        mplugin.registerNode(nodeName, nodeId, nodeCreator, nodeInitializer)
    except:
        sys.stderr.write("Failed to register node: %s" % nodeName)
        raise


def uninitializePlugin(mobject):
    mplugin = mpx.MFnPlugin(mobject)
    try:
        mplugin.deregisterNode(nodeId)
    except:
        sys.stderr.write("Failed to register node: %s" % nodeName)
        raise
